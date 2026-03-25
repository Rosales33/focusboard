from pydantic import BaseModel


class TodayStats(BaseModel):
    pending_tasks: int
    overdue_tasks: int
    completed_today: int
    active_tasks: int
