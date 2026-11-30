from sqlalchemy import select

from datetime import datetime

from sqlalchemy.orm import Session

from app.models.task import Task


def create_task(
    session: Session,
    title: str,
    description: str | None = None,
    status: str = "NEW",
    priority: str = "MEDIUM",
    due_date: datetime | None = None,
) -> Task:

    task = Task(
        title=title,
        description=description,
        status=status,
        priority=priority,
        due_date=due_date,
    )

    session.add(task)
    session.commit()
    session.refresh(task)

    return task

def get_task_by_id(session: Session, task_id: int) -> Task | None:
    return session.get(Task, task_id)

def get_all_tasks(session: Session) -> list[Task]:
    statement = select(Task)
    return list(session.scalars(statement).all())

def update_task(
    session: Session,
    task_id: int,
    title: str | None = None,
    description: str | None = None,
    status: str | None = None,
    priority: str | None = None,
) -> Task | None:

    task = session.get(Task, task_id)

    if task is None:
        return None

    if title is not None:
        task.title = title

    if description is not None:
        task.description = description

    if status is not None:
        task.status = status

    if priority is not None:
        task.priority = priority

    session.commit()
    session.refresh(task)

    return task

def delete_task(session: Session, task_id: int) -> bool:
    task = session.get(Task, task_id)

    if task is None:
        return False

    session.delete(task)
    session.commit()

    return True