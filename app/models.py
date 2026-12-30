from sqlalchemy import Column, Integer, String, DateTime, Boolean
from .database import Base
from datetime import datetime

class TaskDB(Base):
  #Nombre de la tabla
  __tablename__ = "tasks" 
  
  id = Column(Integer,primary_key=True, index=True)
  title = Column(String(100), nullable=False)
  content = Column(String, nullable=False)
  deadline = Column(DateTime, nullable=False)
  is_completed = Column(Boolean, default=False)
  creation_date = Column(DateTime, default= datetime.now)
  