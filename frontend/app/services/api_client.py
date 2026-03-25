from __future__ import annotations

from typing import Any

import httpx


class ApiError(Exception):
    def __init__(self, status_code: int, message: str) -> None:
        self.status_code = status_code
        self.message = message
        super().__init__(message)


class ApiClient:
    def __init__(self, base_url: str) -> None:
        self.base_url = base_url.rstrip("/")
        self.timeout = 10.0

    def _request(
        self,
        method: str,
        path: str,
        token: str | None = None,
        json: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
    ) -> Any:
        headers = {"Accept": "application/json"}
        if token:
            headers["Authorization"] = f"Bearer {token}"

        try:
            response = httpx.request(
                method=method,
                url=f"{self.base_url}{path}",
                json=json,
                params=params,
                headers=headers,
                timeout=self.timeout,
            )
        except httpx.HTTPError as exc:
            raise ApiError(0, "No se pudo conectar con el backend.") from exc

        if response.status_code >= 400:
            detail = "Request failed."
            try:
                payload = response.json()
                detail = payload.get("detail", detail)
            except ValueError:
                detail = response.text or detail
            raise ApiError(response.status_code, detail)

        if response.status_code == 204:
            return None
        return response.json()

    def signup(self, payload: dict[str, Any]) -> dict[str, Any]:
        return self._request("POST", "/auth/signup", json=payload)

    def login(self, payload: dict[str, Any]) -> dict[str, Any]:
        return self._request("POST", "/auth/login", json=payload)

    def get_me(self, token: str) -> dict[str, Any]:
        return self._request("GET", "/auth/me", token=token)

    def list_tasks(
        self,
        token: str,
        status: str | None = None,
        priority: str | None = None,
    ) -> list[dict[str, Any]]:
        params = {}
        if status:
            params["status"] = status
        if priority:
            params["priority"] = priority
        return self._request("GET", "/tasks", token=token, params=params or None)

    def create_task(self, token: str, payload: dict[str, Any]) -> dict[str, Any]:
        return self._request("POST", "/tasks", token=token, json=payload)

    def update_task(self, token: str, task_id: int, payload: dict[str, Any]) -> dict[str, Any]:
        return self._request("PATCH", f"/tasks/{task_id}", token=token, json=payload)

    def delete_task(self, token: str, task_id: int) -> None:
        self._request("DELETE", f"/tasks/{task_id}", token=token)

    def get_today_stats(self, token: str) -> dict[str, Any]:
        return self._request("GET", "/stats/today", token=token)
