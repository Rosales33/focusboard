from fastapi.testclient import TestClient


def test_signup_success(client: TestClient) -> None:
    response = client.post(
        "/auth/signup",
        json={"display_name": "Ada", "email": "ada@example.com", "password": "password123"},
    )

    assert response.status_code == 201
    body = response.json()
    assert body["email"] == "ada@example.com"
    assert body["display_name"] == "Ada"
    assert "created_at" in body


def test_login_success(client: TestClient) -> None:
    client.post(
        "/auth/signup",
        json={"display_name": "Ada", "email": "ada@example.com", "password": "password123"},
    )

    response = client.post(
        "/auth/login",
        json={"email": "ada@example.com", "password": "password123"},
    )

    assert response.status_code == 200
    body = response.json()
    assert body["token_type"] == "bearer"
    assert body["user"]["email"] == "ada@example.com"
    assert body["access_token"]


def test_login_invalid_credentials(client: TestClient) -> None:
    response = client.post(
        "/auth/login",
        json={"email": "missing@example.com", "password": "password123"},
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid email or password."


def test_me_requires_authentication(client: TestClient) -> None:
    response = client.get("/auth/me")

    assert response.status_code == 401


def test_me_with_authentication(client: TestClient, auth_headers: dict[str, str]) -> None:
    response = client.get("/auth/me", headers=auth_headers)

    assert response.status_code == 200
    assert response.json()["email"] == "ada@example.com"
