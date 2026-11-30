from fastapi import FastAPI
from app.routers.task import router as tasks_router

app = FastAPI(
    title="Task Manager API",
    description="API for managing tasks",
    version="1.0.0",
)

app.include_router(tasks_router)

@app.get("/")
def root():
    return {"message": "Task Manager API is running"}