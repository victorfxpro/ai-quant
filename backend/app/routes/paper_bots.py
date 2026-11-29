from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.paper_trading.bots import PaperBotService

router = APIRouter(prefix="/paper-bots", tags=["paper-bots"])


@router.get("")
def list_paper_bots(db: Session = Depends(get_db)):
    service = PaperBotService(db)
    return service.list_bots()


@router.post("")
def create_paper_bot(payload: dict, db: Session = Depends(get_db)):
    service = PaperBotService(db)
    return service.create_bot(
        paper_account_id=int(payload["paper_account_id"]),
        strategy_version_id=int(payload["strategy_version_id"]),
        provider_name=payload["provider_name"],
        evaluation_schedule=payload.get("evaluation_schedule", "1m"),
    )


@router.get("/{paper_bot_id}")
def get_paper_bot(paper_bot_id: int, db: Session = Depends(get_db)):
    service = PaperBotService(db)
    try:
        return service.get_bot(paper_bot_id)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.post("/{paper_bot_id}/start")
def start_paper_bot(paper_bot_id: int, db: Session = Depends(get_db)):
    return PaperBotService(db).transition(paper_bot_id, "running")


@router.post("/{paper_bot_id}/pause")
def pause_paper_bot(paper_bot_id: int, db: Session = Depends(get_db)):
    return PaperBotService(db).transition(paper_bot_id, "paused")


@router.post("/{paper_bot_id}/resume")
def resume_paper_bot(paper_bot_id: int, db: Session = Depends(get_db)):
    return PaperBotService(db).transition(paper_bot_id, "running")


@router.post("/{paper_bot_id}/stop")
def stop_paper_bot(paper_bot_id: int, db: Session = Depends(get_db)):
    return PaperBotService(db).transition(paper_bot_id, "stopped")
