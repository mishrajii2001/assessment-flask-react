def test_empty_list_initially(client):
    # Start mein koi task nahi hona chahiye
    resp = client.get("/tasks")
    assert resp.status_code == 200
    assert resp.get_json() == []


def test_add_task_and_list(client):
    # Naya task add karo
    resp = client.post("/tasks", json={"title": "first task"})
    assert resp.status_code == 201
    data = resp.get_json()
    assert data["title"] == "first task"
    assert "id" in data

    # Ab list mein 1 item hona chahiye
    resp = client.get("/tasks")
    tasks = resp.get_json()
    assert len(tasks) == 1
    assert tasks[0]["title"] == "first task"


def test_update_task(client):
    # Pehle ek task banao
    resp = client.post("/tasks", json={"title": "old title"})
    task = resp.get_json()
    tid = task["id"]

    # Ab usko update karo
    resp = client.put(f"/tasks/{tid}", json={"title": "new title"})
    assert resp.status_code == 200

    # Confirm karo ki title change ho gaya
    resp = client.get("/tasks")
    tasks = resp.get_json()
    assert tasks[0]["title"] == "new title"


def test_delete_task(client):
    # Task banao
    resp = client.post("/tasks", json={"title": "to delete"})
    tid = resp.get_json()["id"]

    # Delete karo
    resp = client.delete(f"/tasks/{tid}")
    assert resp.status_code == 200

    # List ab empty honi chahiye
    resp = client.get("/tasks")
    assert resp.get_json() == []


def test_invalid_update_and_delete(client):
    # Invalid id pe update
    resp = client.put("/tasks/999", json={"title": "nothing"})
    assert resp.status_code == 404

    # Invalid id pe delete
    resp = client.delete("/tasks/999")
    assert resp.status_code == 404
