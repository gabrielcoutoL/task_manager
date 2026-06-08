from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class TaskCreate(BaseModel):
    name: str
    description: str
    start_date: datetime
    deadline: datetime


class TaskResponse(TaskCreate):
    id: int
    created_at: datetime


class TaskUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    start_date: Optional[datetime] = None
    deadline: Optional[datetime] = None
