from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.task import TaskCreate, TaskResponse, TaskUpdate
from app.repositories import task as task_repository

router = APIRouter(
    prefix="/tasks",
    tags=["tasks"]
)
@router.post("/", response_model=TaskResponse, status_code=201)
def create_task_endpoint(
    task_data: TaskCreate,
    db: Session = Depends(get_db),
):
    task = task_repository.create_task(
        session=db,
        title=task_data.title,
        description=task_data.description,
        status=task_data.status.value,
        priority=task_data.priority.value,
        due_date=task_data.due_date,
    )
    return task

@router.get("/", response_model=list[TaskResponse])
def get_tasks_endpoint(
    db: Session = Depends(get_db),
):
    tasks = task_repository.get_all_tasks(session=db)
    return tasks

@router.get("/{task_id}", response_model=TaskResponse)
def get_task_endpoint(
    task_id: int,
    db: Session = Depends(get_db),
):
    task = task_repository.get_task_by_id(session=db, task_id=task_id)
    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )
    return task

@router.patch("/{task_id}", response_model=TaskResponse)
def update_task_endpoint(
    task_id: int,
    task_data: TaskUpdate,
    db: Session = Depends(get_db),
):
    task = task_repository.update_task(
        session=db,
        task_id=task_id,
        title=task_data.title,
        description=task_data.description,
        status=task_data.status.value if task_data.status else None,
        priority=task_data.priority.value if task_data.priority else None,
    )
    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )
    return task

@router.delete("/{task_id}", status_code=204)
def delete_task_endpoint(
    task_id: int,
    db: Session = Depends(get_db),
):
    success = task_repository.delete_task(session=db, task_id=task_id)
    if not success:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )
        