from __future__ import annotations

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.bot_logs import BotLogEntry

router = APIRouter(prefix="/bot-logs", tags=["bot-logs"])


@router.get("")
def list_bot_logs(db: Session = Depends(get_db)):
    return list(db.scalars(select(BotLogEntry).order_by(BotLogEntry.created_at.asc())))
