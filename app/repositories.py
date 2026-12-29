from datetime import datetime

from sqlalchemy.orm import Session

from .models import TaskDB


class TaskRepository:
    """Encapsula las operaciones de persistencia de tareas."""

    def __init__(self, db: Session):
        self._db = db

    def create(self, task: TaskDB) -> TaskDB:
        self._db.add(task)
        self._db.commit()
        self._db.refresh(task)
        return task

    def get_by_id(self, task_id: int) -> TaskDB | None:
        return self._db.query(TaskDB).filter(TaskDB.id == task_id).first()

    def save(self, task: TaskDB) -> TaskDB:
        self._db.commit()
        self._db.refresh(task)
        return task

    def get_expired(self, now: datetime) -> list[TaskDB]:
        return self._db.query(TaskDB).filter(
            TaskDB.deadline < now,
            TaskDB.is_completed.is_(False)
        ).all()
