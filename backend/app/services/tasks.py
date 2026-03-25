from __future__ import annotations

from datetime import datetime, timezone

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.task import Task, TaskPriority, TaskStatus
from app.repositories.task import TaskRepository
from app.schemas.task import TaskCreate, TaskUpdate


class TaskService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.tasks = TaskRepository(db)

    def create_task(self, user_id: int, payload: TaskCreate) -> Task:
        task = Task(
            user_id=user_id,
            title=payload.title,
            description=payload.description,
            priority=payload.priority,
            status=payload.status,
            due_date=payload.due_date,
        )
        self._sync_completion(task, task.status)
        return self.tasks.create(task)

    def list_tasks(
        self,
        user_id: int,
        status_filter: TaskStatus | None = None,
        priority_filter: TaskPriority | None = None,
    ) -> list[Task]:
        return self.tasks.list_for_user(
            user_id=user_id,
            status_filter=status_filter,
            priority_filter=priority_filter,
        )

    def get_task(self, user_id: int, task_id: int) -> Task:
        task = self.tasks.get_by_id(task_id)
        if task is None or task.user_id != user_id:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found.")
        return task

    def update_task(self, user_id: int, task_id: int, payload: TaskUpdate) -> Task:
        task = self.get_task(user_id, task_id)
        update_data = payload.model_dump(exclude_unset=True)
        new_status = update_data.get("status", task.status)

        for field, value in update_data.items():
            setattr(task, field, value)

        task.updated_at = datetime.now(timezone.utc)
        self._sync_completion(task, new_status)
        return self.tasks.save(task)

    def delete_task(self, user_id: int, task_id: int) -> None:
        task = self.get_task(user_id, task_id)
        self.tasks.delete(task)

    @staticmethod
    def _sync_completion(task: Task, status_value: TaskStatus) -> None:
        if status_value == TaskStatus.COMPLETED:
            task.completed_at = task.completed_at or datetime.now(timezone.utc)
        else:
            task.completed_at = None
