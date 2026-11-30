from app.db.session import SessionLocal
from app.repositories.task import create_task


with SessionLocal() as session:
    task = create_task(
        session=session,
        title="My first task",
    )

    print(f"ID: {task.id}")
    print(f"Title: {task.title}")
    print(f"Status: {task.status}")
    print(f"Priority: {task.priority}")
    print(f"Created: {task.created_at}")