from app.db.session import SessionLocal
from app.repositories.task import get_all_tasks

with SessionLocal() as session:
    tasks = get_all_tasks(session)

    for task in tasks:
        print(f"{task.id}: {task.title} [{task.status}]")