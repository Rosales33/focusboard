from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, datetime

import flet as ft

from app.services.api_client import ApiClient
from app.utils.config import FrontendSettings
from app.utils.storage import SessionStorage


@dataclass
class UserSession:
    access_token: str
    token_type: str
    user: dict


@dataclass
class TaskItem:
    id: int
    user_id: int
    title: str
    description: str | None
    priority: str
    status: str
    due_date: date | None
    created_at: datetime
    updated_at: datetime
    completed_at: datetime | None

    @classmethod
    def from_api(cls, payload: dict) -> "TaskItem":
        return cls(
            id=payload["id"],
            user_id=payload["user_id"],
            title=payload["title"],
            description=payload.get("description"),
            priority=payload["priority"],
            status=payload["status"],
            due_date=date.fromisoformat(payload["due_date"]) if payload.get("due_date") else None,
            created_at=datetime.fromisoformat(payload["created_at"]),
            updated_at=datetime.fromisoformat(payload["updated_at"]),
            completed_at=(
                datetime.fromisoformat(payload["completed_at"])
                if payload.get("completed_at")
                else None
            ),
        )


@dataclass
class TodayStats:
    pending_tasks: int = 0
    overdue_tasks: int = 0
    completed_today: int = 0
    active_tasks: int = 0

    @classmethod
    def from_api(cls, payload: dict) -> "TodayStats":
        return cls(**payload)


@dataclass
class AppState:
    page: ft.Page
    api_client: ApiClient
    settings: FrontendSettings
    storage: SessionStorage = field(init=False)
    session: UserSession | None = None
    tasks: list[TaskItem] = field(default_factory=list)
    stats: TodayStats = field(default_factory=TodayStats)
    status_filter: str = ""
    priority_filter: str = ""
    loading: bool = False

    def __post_init__(self) -> None:
        self.storage = SessionStorage(self.settings.session_file)

    def set_loading(self, value: bool) -> None:
        self.loading = value

    def restore_session(self) -> None:
        payload = self.storage.load()
        if not payload:
            return
        try:
            user = self.api_client.get_me(payload["access_token"])
        except Exception:
            self.storage.clear()
            return
        self.session = UserSession(
            access_token=payload["access_token"],
            token_type=payload.get("token_type", "bearer"),
            user=user,
        )

    def signup(self, display_name: str, email: str, password: str) -> None:
        self.api_client.signup(
            {
                "display_name": display_name or None,
                "email": email,
                "password": password,
            }
        )

    def login(self, email: str, password: str) -> None:
        payload = self.api_client.login({"email": email, "password": password})
        self.session = UserSession(
            access_token=payload["access_token"],
            token_type=payload["token_type"],
            user=payload["user"],
        )
        self.storage.save(
            {
                "access_token": payload["access_token"],
                "token_type": payload["token_type"],
                "user": payload["user"],
            }
        )

    def logout(self) -> None:
        self.session = None
        self.tasks = []
        self.stats = TodayStats()
        self.storage.clear()

    def load_dashboard_data(self) -> None:
        if not self.session:
            return
        self.tasks = [
            TaskItem.from_api(item)
            for item in self.api_client.list_tasks(
                self.session.access_token,
                status=self.status_filter or None,
                priority=self.priority_filter or None,
            )
        ]
        self.stats = TodayStats.from_api(self.api_client.get_today_stats(self.session.access_token))

    def apply_filters(self, status: str | None = None, priority: str | None = None) -> None:
        if status is not None:
            self.status_filter = status
        if priority is not None:
            self.priority_filter = priority
        self.load_dashboard_data()

    def create_task(self, payload: dict) -> None:
        if not self.session:
            return
        self.api_client.create_task(self.session.access_token, payload)
        self.load_dashboard_data()

    def update_task(self, task_id: int, payload: dict) -> None:
        if not self.session:
            return
        self.api_client.update_task(self.session.access_token, task_id, payload)
        self.load_dashboard_data()

    def toggle_task_completion(self, task: TaskItem) -> None:
        target_status = "completed" if task.status != "completed" else "pending"
        self.update_task(task.id, {"status": target_status})

    def delete_task(self, task_id: int) -> None:
        if not self.session:
            return
        self.api_client.delete_task(self.session.access_token, task_id)
        self.load_dashboard_data()
