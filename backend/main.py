
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from database import (
    create_table,
    insert_task,
    fetch_tasks,
    update_task,
    delete_task
)

app = FastAPI()

# Allow React to communicate with FastAPI
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create database table
create_table()


# Define incoming task data
class Task(BaseModel):
    title: str
    description: str = ""


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to Task Manager API"
    }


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

    task_id = insert_task(
        task.title,
        task.description
    )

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

    return {
        "message": "Task status updated successfully"
    }


# Delete a task
@app.delete("/tasks/{task_id}")
def remove_task(task_id: int):

    deleted = delete_task(task_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return {
        "message": "Task deleted successfully"
    }
