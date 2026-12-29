from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from typing import List

from .database import engine, Base, get_db
from .repositories import TaskRepository
from .schemas import TaskCreateSchema, TaskResponseSchema
from .services import TaskManager

Base.metadata.create_all(bind=engine)


app = FastAPI(title="Task Management API", version="1.0.0")

@app.exception_handler(RequestValidationError)
def validation_exception_handler(request, exc):
    errors = exc.errors()
    is_body_error = any(error["loc"][0] == "body" for error in errors)
    if not is_body_error:
        return JSONResponse(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            content={"detail": "Datos de entrada no válidos", "errors": errors}
        )
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={"detail": "Datos de entrada no válidos", "errors": errors}
    )

@app.get("/")
def root():
    return {"message": "Task Management API"}


def get_task_manager(db: Session = Depends(get_db)) -> TaskManager:
    return TaskManager(TaskRepository(db))


@app.post("/tasks/", response_model=TaskResponseSchema, status_code=status.HTTP_201_CREATED)
def create_task(task: TaskCreateSchema, task_manager: TaskManager = Depends(get_task_manager)):
    try:
        return task_manager.create_task(task)
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(exc)
        ) from exc

@app.get("/tasks/expired", response_model=List[TaskResponseSchema])
def get_expired_tasks(task_manager: TaskManager = Depends(get_task_manager)):
    return task_manager.get_expired_tasks()

@app.get("/tasks/{task_id}", response_model=TaskResponseSchema)
def get_task_by_id(task_id: int, task_manager: TaskManager = Depends(get_task_manager)):
    task = task_manager.get_task_by_id(task_id)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tarea no encontrada",
        )
    return task



@app.put("/tasks/{task_id}/complete", response_model=TaskResponseSchema)
def complete_task(task_id: int, task_manager: TaskManager = Depends(get_task_manager)):
    task = task_manager.mark_as_completed(task_id)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tarea no encontrada"
        )
    return task


