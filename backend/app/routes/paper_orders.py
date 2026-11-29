from __future__ import annotations

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.paper_orders import PaperOrder

router = APIRouter(prefix="/paper-orders", tags=["paper-orders"])


@router.get("")
def list_paper_orders(db: Session = Depends(get_db)):
    return list(db.scalars(select(PaperOrder).order_by(PaperOrder.created_at.asc())))
