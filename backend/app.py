from flask import Flask, jsonify, request
from flask_cors import CORS  # NEW

app = Flask(__name__)
CORS(app)  # allow frontend to call this API


# ---------------- Basic health route ----------------
@app.route("/")
def home():
    return jsonify({"message": "Backend running successfully"})


# --------------- In-memory data store ---------------

# list of tasks stored in memory
tasks = []
next_id = 1


def reset_data():
    """
    Helper function used by tests.
    It clears the tasks list and resets the id counter.
    """
    global tasks, next_id
    tasks = []
    next_id = 1


# make sure data is clean when app starts
reset_data()


# -------------------- CRUD APIs ---------------------

# GET /tasks  -> return all tasks
@app.route("/tasks", methods=["GET"])
def get_tasks():
    return jsonify(tasks)


# POST /tasks -> create a new task
@app.route("/tasks", methods=["POST"])
def add_task():
    global next_id

    data = request.get_json() or {}
    title = (data.get("title") or "").strip()

    if not title:
        return jsonify({"error": "title required"}), 400

    task = {
        "id": next_id,
        "title": title
    }
    next_id += 1
    tasks.append(task)

    return jsonify(task), 201


# PUT /tasks/<id> -> update existing task
@app.route("/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id):
    data = request.get_json() or {}

    for t in tasks:
        if t["id"] == task_id:
            if "title" in data:
                new_title = (data.get("title") or "").strip()
                if not new_title:
                    return jsonify({"error": "title cannot be empty"}), 400
                t["title"] = new_title
            return jsonify(t)

    return jsonify({"error": "not found"}), 404


# DELETE /tasks/<id> -> delete task
@app.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    global tasks

    before = len(tasks)
    tasks = [t for t in tasks if t["id"] != task_id]

    if len(tasks) == before:
        return jsonify({"error": "not found"}), 404

    return jsonify({"message": "deleted"})


# -------------------- main entry --------------------

if __name__ == "__main__":
    app.run(debug=True)
