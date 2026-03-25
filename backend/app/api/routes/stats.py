from __future__ import annotations

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.dependencies import get_current_user
from app.db.session import get_db_session
from app.models.user import User
from app.schemas.stats import TodayStats
from app.services.stats import StatsService

router = APIRouter()


@router.get("/today", response_model=TodayStats)
def get_today_stats(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db_session),
) -> TodayStats:
    return StatsService(db).get_today_stats(current_user.id)
