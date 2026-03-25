from __future__ import annotations

from datetime import date, datetime, time, timezone

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models.task import Task, TaskStatus
from app.schemas.stats import TodayStats


class StatsService:
    def __init__(self, db: Session) -> None:
        self.db = db

    def get_today_stats(self, user_id: int) -> TodayStats:
        today = date.today()
        start_of_day = datetime.combine(today, time.min, tzinfo=timezone.utc)
        end_of_day = datetime.combine(today, time.max, tzinfo=timezone.utc)

        pending_tasks = self.db.scalar(
            select(func.count()).select_from(Task).where(
                Task.user_id == user_id,
                Task.status == TaskStatus.PENDING,
            )
        )
        overdue_tasks = self.db.scalar(
            select(func.count()).select_from(Task).where(
                Task.user_id == user_id,
                Task.status != TaskStatus.COMPLETED,
                Task.due_date.is_not(None),
                Task.due_date < today,
            )
        )
        completed_today = self.db.scalar(
            select(func.count()).select_from(Task).where(
                Task.user_id == user_id,
                Task.completed_at.is_not(None),
                Task.completed_at >= start_of_day,
                Task.completed_at <= end_of_day,
            )
        )
        active_tasks = self.db.scalar(
            select(func.count()).select_from(Task).where(
                Task.user_id == user_id,
                Task.status != TaskStatus.COMPLETED,
            )
        )

        return TodayStats(
            pending_tasks=int(pending_tasks or 0),
            overdue_tasks=int(overdue_tasks or 0),
            completed_today=int(completed_today or 0),
            active_tasks=int(active_tasks or 0),
        )
