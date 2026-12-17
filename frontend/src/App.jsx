
import { useState, useEffect } from "react";
import "./App.css";

const API_URL = "http://127.0.0.1:8000";

function App() {

  const [tasks, setTasks] = useState([]);
  const [title, setTitle] = useState("");
  const [description, setDescription] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  // Fetch all tasks from FastAPI
  async function fetchTasks() {
    try {
      const response = await fetch(`${API_URL}/tasks`);

      if (!response.ok) {
        throw new Error("Could not retrieve tasks");
      }

      const data = await response.json();
      setTasks(data);

    } catch (error) {
      setError(error.message);
    }
  }

  // Load tasks when React component starts
  useEffect(() => {
    fetchTasks();
  }, []);

  // Create a new task
  async function addTask(e) {
    e.preventDefault();

    if (!title.trim()) {
      setError("Please enter a task title");
      return;
    }

    setLoading(true);
    setError("");

    try {
      const response = await fetch(`${API_URL}/tasks`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          title: title,
          description: description
        })
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Could not create task");
      }

      setTitle("");
      setDescription("");

      await fetchTasks();

    } catch (error) {
      setError(error.message);
    } finally {
      setLoading(false);
    }
  }

  // Toggle task completion
  async function toggleTask(taskId) {
    try {
      const response = await fetch(`${API_URL}/tasks/${taskId}`, {
        method: "PATCH"
      });

      if (!response.ok) {
        throw new Error("Could not update task");
      }

      await fetchTasks();

    } catch (error) {
      setError(error.message);
    }
  }

  // Delete a task
  async function removeTask(taskId) {
    try {
      const response = await fetch(`${API_URL}/tasks/${taskId}`, {
        method: "DELETE"
      });

      if (!response.ok) {
        throw new Error("Could not delete task");
      }

      await fetchTasks();

    } catch (error) {
      setError(error.message);
    }
  }

  return (
    <div className="container">

      <h1>My Task Manager</h1>

      <p className="subtitle">
        Organize your daily activities
      </p>

      <form onSubmit={addTask} className="task-form">

        <input
          type="text"
          placeholder="Enter task title"
          value={title}
          onChange={(e) => setTitle(e.target.value)}
        />

        <textarea
          placeholder="Enter task description"
          value={description}
          onChange={(e) => setDescription(e.target.value)}
        />

        <button type="submit" disabled={loading}>
          {loading ? "Adding..." : "Add Task"}
        </button>

      </form>

      {error && <p className="error">{error}</p>}

      <h2>My Tasks ({tasks.length})</h2>

      <div className="task-list">

        {tasks.length === 0 ? (
          <p>No tasks available. Add your first task!</p>
        ) : (
          tasks.map((task) => (

            <div className="task-card" key={task.id}>

              <div>
                <h3 className={task.completed ? "completed" : ""}>
                  {task.title}
                </h3>

                <p>{task.description}</p>

                <small>
                  Status: {task.completed ? "Completed" : "Pending"}
                </small>
              </div>

              <div className="actions">

                <button
                  type="button"
                  onClick={() => toggleTask(task.id)}
                >
                  {task.completed ? "Undo" : "Complete"}
                </button>

                <button
                  type="button"
                  className="delete-button"
                  onClick={() => removeTask(task.id)}
                >
                  Delete
                </button>

              </div>

            </div>

          ))
        )}

      </div>

    </div>
  );
}

export default App;
