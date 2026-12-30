from pydantic import BaseModel, Field
from datetime import datetime

class TaskCreateSchema(BaseModel):
    title: str = Field(min_length=1, max_length=100, description="Titulo de la tarea")
    content: str = Field(min_length=1, max_length=100, description="La tarea")
    deadline: datetime = Field(description="Fecha y hora limite de la tarea")

class TaskUpdate(BaseModel):
    is_completed: bool = Field(description="Tarea completada?")


class TaskResponseSchema(BaseModel):
    id: int
    title: str
    content: str
    deadline: datetime
    is_completed: bool
    creation_date: datetime

    class Config:
        orm_mode = True
        from_attributes = True