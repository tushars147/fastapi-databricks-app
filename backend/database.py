import sqlite3
from pathlib import Path

DATABASE_NAME = Path(__file__).resolve().parent / "tasks.db"


def get_connection():
    connection = sqlite3.connect(str(DATABASE_NAME))
    connection.row_factory = sqlite3.Row
    return connection


def create_table():
    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            completed INTEGER DEFAULT 0
        )
    """)

    connection.commit()
    connection.close()


def insert_task(title, description):
    connection = get_connection()

    cursor = connection.execute(
        """
        INSERT INTO tasks (title, description)
        VALUES (?, ?)
        """,
        (title, description)
    )

    task_id = cursor.lastrowid

    connection.commit()
    connection.close()

    return task_id


def fetch_tasks():
    connection = get_connection()

    cursor = connection.execute(
        "SELECT * FROM tasks ORDER BY id DESC"
    )

    tasks = [dict(row) for row in cursor.fetchall()]

    connection.close()

    return tasks


def update_task(task_id):
    connection = get_connection()

    cursor = connection.execute(
        """
        UPDATE tasks
        SET completed = CASE
            WHEN completed = 0 THEN 1
            ELSE 0
        END
        WHERE id = ?
        """,
        (task_id,)
    )

    connection.commit()
    updated = cursor.rowcount > 0
    connection.close()

    return updated


def delete_task(task_id):
    connection = get_connection()

    cursor = connection.execute(
        "DELETE FROM tasks WHERE id = ?",
        (task_id,)
    )

    connection.commit()
    deleted = cursor.rowcount > 0
    connection.close()

    return deleted
