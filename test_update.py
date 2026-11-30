from app.db.session import SessionLocal
from app.repositories.task import update_task

with SessionLocal() as session:
    task = update_task(
        session=session,
        task_id=4,
        title="Learn FastAPI",
        status="IN_PROGRESS",
    )

    if task is None:
        print("Task not found")
    else:
        print(f"ID: {task.id}")
        print(f"Title: {task.title}")
        print(f"Status: {task.status}")
        print(f"Priority: {task.priority}")