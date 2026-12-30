from datetime import datetime, timedelta

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.database import Base, get_db
from app.main import app


@pytest.fixture
def client():
    test_engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    TestingSessionLocal = sessionmaker(
        autocommit=False,
        autoflush=False,
        bind=test_engine,
    )
    Base.metadata.create_all(bind=test_engine)

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    try:
        with TestClient(app) as test_client:
            yield test_client
    finally:
        app.dependency_overrides.pop(get_db, None)
        Base.metadata.drop_all(bind=test_engine)
        test_engine.dispose()


def _create_task(client, deadline=None):
    payload = {
        "title": "Estudiar POO",
        "content": "Revisar arquitectura en capas",
        "deadline": (deadline or datetime.now() + timedelta(days=5)).isoformat(),
    }
    return client.post("/tasks/", json=payload)


def test_crear_tarea(client):
    response = _create_task(client)

    assert response.status_code == 201
    data = response.json()
    assert data["id"] > 0
    assert data["title"] == "Estudiar POO"


def test_obtener_tarea(client):
    create_response = _create_task(client)
    task_id = create_response.json()["id"]

    response = client.get(f"/tasks/{task_id}")

    assert response.status_code == 200
    assert response.json()["id"] == task_id
    assert response.json()["title"] == "Estudiar POO"


def test_marcar_tarea_completada(client):
    create_response = _create_task(client)
    task_id = create_response.json()["id"]

    response = client.put(f"/tasks/{task_id}/complete")

    assert response.status_code == 200
    assert response.json()["is_completed"] is True


def test_obtener_tareas_caducadas(client):
    expired_deadline = datetime.now() - timedelta(days=1)
    create_response = _create_task(client, deadline=expired_deadline)
    expired_id = create_response.json()["id"]

    response = client.get("/tasks/expired")

    assert response.status_code == 200
    assert any(task["id"] == expired_id for task in response.json())


def test_datos_incorrectos_y_tarea_inexistente(client):
    blank_title_response = client.post(
        "/tasks/",
        json={
            "title": "   ",
            "content": "Contenido válido",
            "deadline": datetime.now().isoformat(),
        },
    )
    assert blank_title_response.status_code == 400

    empty_title_response = client.post(
        "/tasks/",
        json={
            "title": "",
            "content": "Contenido válido",
            "deadline": datetime.now().isoformat(),
        },
    )
    assert empty_title_response.status_code == 400

    missing_task_response = client.get("/tasks/999999")
    assert missing_task_response.status_code == 404

    invalid_id_response = client.get("/tasks/abc")
    assert invalid_id_response.status_code == 422
