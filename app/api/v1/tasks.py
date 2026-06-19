# pyrefly: ignore [missing-import]

from anyio.abc import TaskStatus
from typing import Optional
from app.services import task_service
import uuid
from typing import List
from fastapi import Depends, status
from sqlalchemy.orm import Session
from fastapi import APIRouter
from app.db.database import get_db
from app.schemas.task import TaskCreate, TaskUpdate, TaskResponse
from app.db.models import TaskStatus, TaskPriority

router = APIRouter()

# ---------------------------- CRUD Functions ----------------------------

@router.post("/tasks", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
def create_task(task: TaskCreate, session: Session = Depends(get_db)):
    return task_service.create_task(task, session)

@router.get("/tasks", response_model=List[TaskResponse])
def get_tasks(session: Session = Depends(get_db), status: Optional[TaskStatus] = None, priority: Optional[TaskPriority] = None):
    return task_service.get_tasks(session, status, priority)

@router.get("/tasks/{task_id}", response_model=TaskResponse)
def get_task(task_id: uuid.UUID, session: Session = Depends(get_db)):
    return task_service.get_task(task_id, session)
    
@router.put("/tasks/{task_id}", response_model=TaskResponse)
def update_task(task_id: uuid.UUID, task: TaskUpdate, session: Session = Depends(get_db)):
    return task_service.update_task(task_id, task, session)

@router.patch("/tasks/{task_id}", response_model=TaskResponse)
def update_task_field(task_id: uuid.UUID, task: TaskUpdate, session: Session = Depends(get_db)):
    return task_service.update_task_field(task_id, task, session)

@router.delete("/tasks/{task_id}", response_model=TaskResponse)
def delete_task(task_id: uuid.UUID, session: Session = Depends(get_db)):
    return task_service.delete_task(task_id, session)
