# pyrefly: ignore [missing-import]

# - Contains all the functions to create, get, delete, update functions 

from app.db.models import Task, TaskStatus, TaskPriority
from app.schemas.task import TaskCreate, TaskUpdate, TaskResponse
from sqlalchemy.orm import Session
from sqlalchemy.future import select
from sqlalchemy import update
from sqlalchemy import delete
from fastapi import HTTPException, status, Query
import uuid
from typing import Optional

# Create a new task
def create_task(task: TaskCreate, session: Session) -> TaskResponse:
    db_task = Task(**task.model_dump())

    try:
        session.add(db_task)
        session.commit()
        session.refresh(db_task)
        return db_task
    except Exception as e:
        session.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )

# Get all the tasks, with optional query parameters and pagination
def get_tasks(
    session: Session,
    status: Optional[TaskStatus] = None,
    priority: Optional[TaskPriority] = None,
    limit: int = 10,
    offset: int = 0,
) -> list[TaskResponse]:

    query = select(Task)
    try: 
        if status:
            query = query.where(Task.status == status)
        if priority:
            query = query.where(Task.priority == priority)
        query = query.offset(offset).limit(limit)
        result = session.execute(query)
        tasks = result.scalars().all()
        return tasks

    except Exception as e:
        session.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )

# Get a single task by ID
def get_task(task_id: uuid.UUID, session: Session) -> TaskResponse:
    result = session.execute(select(Task).where(Task.id == task_id))
    task = result.scalar_one_or_none()
    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )
    return task

# Update a complete task
def update_task(task_id: uuid.UUID, task: TaskUpdate, session: Session) -> TaskResponse:
    result = session.execute(select(Task).where(Task.id == task_id))
    task = result.scalar_one_or_none()
    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )
    task.title = task.title
    task.description = task.description
    task.priority = task.priority
    task.status = task.status
    session.commit()
    session.refresh(task)
    return task

# Update only one field of a task
def update_task_field(task_id: uuid.UUID, task: TaskUpdate, session: Session) -> TaskResponse:
    result = session.execute(select(Task).where(Task.id == task_id))
    task = result.scalar_one_or_none()
    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )
    task.title = task.title
    task.description = task.description
    task.priority = task.priority
    task.status = task.status
    session.commit()
    session.refresh(task)
    return task

# Delete only one task
def delete_task(task_id: uuid.UUID, session: Session) -> TaskResponse:
    result = session.execute(select(Task).where(Task.id == task_id))
    task = result.scalar_one_or_none()
    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )
    session.delete(task)
    session.commit()
    return task

