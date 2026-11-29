from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.paper_positions import PaperPosition
from app.paper_trading.execution import PaperExecutionService

router = APIRouter(prefix="/paper-positions", tags=["paper-positions"])


@router.get("")
def list_paper_positions(db: Session = Depends(get_db)):
    return list(db.scalars(select(PaperPosition).order_by(PaperPosition.created_at.asc())))


@router.post("/{position_id}/close")
def close_paper_position(position_id: int, payload: dict, db: Session = Depends(get_db)):
    position = db.get(PaperPosition, position_id)
    if position is None:
        raise HTTPException(status_code=404, detail=f"Paper position {position_id} was not found")
    service = PaperExecutionService(db)
    return service.manual_close_position(position, float(payload.get("close_price", position.average_entry_price)))
