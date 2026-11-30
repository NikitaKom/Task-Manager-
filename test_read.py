from app.db.session import SessionLocal
from app.repositories.task import get_task_by_id

with SessionLocal() as session:
    task = get_task_by_id(session, 5)

    if task is None:
        print("Task not found")
    else:
        print(f"ID: {task.id}")
        print(f"Title: {task.title}")
        print(f"Status: {task.status}")