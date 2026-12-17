
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from .database import (
    create_table,
    insert_task,
    fetch_tasks,
    update_task,
    delete_task
)

app = FastAPI()

# Create database table
create_table()


class Task(BaseModel):
    title: str
    description: str = ""


# Health check
@app.get("/health")
def health():
    return {"status": "healthy"}


# Get all tasks
@app.get("/tasks")
def get_tasks():
    return fetch_tasks()


# Create a new task
@app.post("/tasks")
def create_task(task: Task):
    if not task.title.strip():
        raise HTTPException(
            status_code=400,
            detail="Task title cannot be empty"
        )

    task_id = insert_task(task.title, task.description)

    return {
        "message": "Task created successfully",
        "task_id": task_id
    }


# Mark task as completed or incomplete
@app.patch("/tasks/{task_id}")
def complete_task(task_id: int):
    updated = update_task(task_id)

    if not updated:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return {"message": "Task status updated successfully"}


# Delete a task
@app.delete("/tasks/{task_id}")
def remove_task(task_id: int):
    deleted = delete_task(task_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return {"message": "Task deleted successfully"}


# Serve React frontend
frontend_dist = (
    Path(__file__).resolve().parent.parent
    / "frontend"
    / "dist"
)

app.mount(
    "/",
    StaticFiles(directory=frontend_dist, html=True),
    name="frontend"
)
