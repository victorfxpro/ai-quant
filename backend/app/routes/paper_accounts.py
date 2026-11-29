from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.paper_trading.accounts import PaperAccountService

router = APIRouter(prefix="/paper-accounts", tags=["paper-accounts"])


@router.get("")
def list_paper_accounts(db: Session = Depends(get_db)):
    service = PaperAccountService(db)
    return [
        {
            "id": account.id,
            "name": account.name,
            "base_currency": account.base_currency,
            "starting_cash": account.starting_cash,
            "current_cash": account.current_cash,
            "current_equity": account.current_equity,
            "status": account.status,
        }
        for account in service.list_accounts()
    ]


@router.post("")
def create_paper_account(payload: dict | None = None, db: Session = Depends(get_db)):
    payload = payload or {}
    service = PaperAccountService(db)
    return service.create_account(
        name=payload.get("name", "Default Paper Account"),
        base_currency=payload.get("base_currency", "USD"),
        starting_cash=float(payload.get("starting_cash", 10000.0)),
    )
