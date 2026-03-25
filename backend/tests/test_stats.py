from datetime import date, timedelta

from fastapi.testclient import TestClient


def test_today_stats_basic(client: TestClient, auth_headers: dict[str, str]) -> None:
    client.post(
        "/tasks",
        headers=auth_headers,
        json={
            "title": "Overdue task",
            "description": "Needs attention",
            "priority": "high",
            "status": "pending",
            "due_date": str(date.today() - timedelta(days=1)),
        },
    )
    client.post(
        "/tasks",
        headers=auth_headers,
        json={
            "title": "Completed task",
            "description": "Done",
            "priority": "medium",
            "status": "completed",
            "due_date": str(date.today()),
        },
    )

    response = client.get("/stats/today", headers=auth_headers)

    assert response.status_code == 200
    assert response.json() == {
        "pending_tasks": 1,
        "overdue_tasks": 1,
        "completed_today": 1,
        "active_tasks": 1,
    }
