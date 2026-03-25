from fastapi.testclient import TestClient


def test_create_task_authenticated(client: TestClient, auth_headers: dict[str, str]) -> None:
    response = client.post(
        "/tasks",
        headers=auth_headers,
        json={
            "title": "Plan sprint",
            "description": "Review priorities",
            "priority": "high",
            "status": "pending",
            "due_date": None,
        },
    )

    assert response.status_code == 201
    body = response.json()
    assert body["title"] == "Plan sprint"
    assert body["priority"] == "high"
    assert body["status"] == "pending"


def test_user_cannot_read_or_modify_other_user_tasks(client: TestClient, auth_headers: dict[str, str]) -> None:
    owner_response = client.post(
        "/tasks",
        headers=auth_headers,
        json={
            "title": "Private task",
            "description": "Owner only",
            "priority": "medium",
            "status": "pending",
            "due_date": None,
        },
    )
    task_id = owner_response.json()["id"]

    client.post(
        "/auth/signup",
        json={"display_name": "Grace", "email": "grace@example.com", "password": "password123"},
    )
    login_response = client.post(
        "/auth/login",
        json={"email": "grace@example.com", "password": "password123"},
    )
    other_headers = {"Authorization": f"Bearer {login_response.json()['access_token']}"}

    get_response = client.get(f"/tasks/{task_id}", headers=other_headers)
    patch_response = client.patch(
        f"/tasks/{task_id}",
        headers=other_headers,
        json={"status": "completed"},
    )

    assert get_response.status_code == 404
    assert patch_response.status_code == 404
