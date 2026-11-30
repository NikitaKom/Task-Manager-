from app.db.session import SessionLocal
from app.repositories.task import delete_task

with SessionLocal() as session:
    result = delete_task(
        session=session,
        task_id=5,
    )

    if result:
        print("Task successfully deleted")
    else:
        print("Task not found")