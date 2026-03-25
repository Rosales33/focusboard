from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.task import Task, TaskPriority, TaskStatus


class TaskRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def create(self, task: Task) -> Task:
        self.db.add(task)
        self.db.commit()
        self.db.refresh(task)
        return task

    def get_by_id(self, task_id: int) -> Task | None:
        return self.db.get(Task, task_id)

    def list_for_user(
        self,
        user_id: int,
        status_filter: TaskStatus | None = None,
        priority_filter: TaskPriority | None = None,
    ) -> list[Task]:
        statement = select(Task).where(Task.user_id == user_id)
        if status_filter is not None:
            statement = statement.where(Task.status == status_filter)
        if priority_filter is not None:
            statement = statement.where(Task.priority == priority_filter)
        statement = statement.order_by(Task.created_at.desc())
        return list(self.db.scalars(statement))

    def save(self, task: Task) -> Task:
        self.db.add(task)
        self.db.commit()
        self.db.refresh(task)
        return task

    def delete(self, task: Task) -> None:
        self.db.delete(task)
        self.db.commit()
