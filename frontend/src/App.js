import React, { useEffect, useState } from "react";
import "./App.css";

const API_URL = "http://127.0.0.1:5000"; // Flask backend URL

function App() {
  const [tasks, setTasks] = useState([]);
  const [title, setTitle] = useState("");
  const [editingId, setEditingId] = useState(null);

  // Backend se tasks load karna
  const loadTasks = () => {
    fetch(API_URL + "/tasks")
      .then((res) => res.json())
      .then((data) => setTasks(data))
      .catch((err) => console.error("error loading tasks", err));
  };

  // Page load hote hi ek baar call
  useEffect(() => {
    loadTasks();
  }, []);

  // Naya task add karna
  const addTask = () => {
    const trimmed = title.trim();
    if (!trimmed) {
      alert("Title required");
      return;
    }

    fetch(API_URL + "/tasks", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ title: trimmed }),
    })
      .then((res) => res.json())
      .then(() => {
        setTitle("");
        loadTasks();
      });
  };

  // Edit mode start
  const startEdit = (task) => {
    setEditingId(task.id);
    setTitle(task.title);
  };

  // Edit save karna
  const saveTask = () => {
    const trimmed = title.trim();
    if (!trimmed) {
      alert("Title cannot be empty");
      return;
    }

    fetch(`${API_URL}/tasks/${editingId}`, {
      method: "PUT",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ title: trimmed }),
    })
      .then((res) => res.json())
      .then(() => {
        setEditingId(null);
        setTitle("");
        loadTasks();
      });
  };

  // Task delete karna
  const deleteTask = (id) => {
    if (!window.confirm("Delete this task?")) return;

    fetch(`${API_URL}/tasks/${id}`, { method: "DELETE" })
      .then(() => loadTasks());
  };

  // Edit cancel
  const cancelEdit = () => {
    setEditingId(null);
    setTitle("");
  };

  return (
    <div style={{ padding: 20, maxWidth: 500, margin: "0 auto" }}>
      <h2>Task Manager</h2>

      <div style={{ marginBottom: 10 }}>
        <input
          style={{ padding: 6, width: "70%" }}
          placeholder="Task title..."
          value={title}
          onChange={(e) => setTitle(e.target.value)}
        />

        {editingId === null ? (
          <button style={{ marginLeft: 8 }} onClick={addTask}>
            Add
          </button>
        ) : (
          <>
            <button style={{ marginLeft: 8 }} onClick={saveTask}>
              Save
            </button>
            <button style={{ marginLeft: 8 }} onClick={cancelEdit}>
              Cancel
            </button>
          </>
        )}
      </div>

      {tasks.length === 0 ? (
        <p>No tasks yet.</p>
      ) : (
        <ul>
          {tasks.map((t) => (
            <li key={t.id} style={{ marginBottom: 6 }}>
              {t.title}
              <button
                style={{ marginLeft: 8 }}
                onClick={() => startEdit(t)}
              >
                Edit
              </button>
              <button
                style={{ marginLeft: 4 }}
                onClick={() => deleteTask(t.id)}
              >
                Delete
              </button>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}

export default App;
