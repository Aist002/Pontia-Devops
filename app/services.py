from datetime import datetime

from .models import TaskDB
from .repositories import TaskRepository
from .schemas import TaskCreateSchema


class TaskManager:
    """Aplica las reglas de negocio para la gestión de tareas."""

    def __init__(self, repository: TaskRepository):
        self._repository = repository

    def create_task(self, task_data: TaskCreateSchema) -> TaskDB:
        title = task_data.title.strip()
        content = task_data.content.strip()
        if not title:
            raise ValueError("El título no puede estar vacío")
        if not content:
            raise ValueError("El contenido no puede estar vacío")

        task = TaskDB(
            title=title,
            content=content,
            deadline=task_data.deadline,
            is_completed=False,
            creation_date=datetime.now()
        )
        return self._repository.create(task)

    def get_task_by_id(self, task_id: int) -> TaskDB | None:
        return self._repository.get_by_id(task_id)

    def mark_as_completed(self, task_id: int) -> TaskDB | None:
        task = self.get_task_by_id(task_id)
        if task is None:
            return None

        if not task.is_completed:
            task.is_completed = True
            return self._repository.save(task)
        return task

    def get_expired_tasks(self) -> list[TaskDB]:
        return self._repository.get_expired(datetime.now())
    