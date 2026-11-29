from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.services.ai_strategy_service import AIStrategyService

router = APIRouter(prefix="/ai", tags=["ai"])


def _service(db: Session) -> AIStrategyService:
    return AIStrategyService(db)


@router.post("/generate-strategy")
def generate_strategy(payload: dict, db: Session = Depends(get_db)):
    prompt = payload.get("prompt", "")
    template = payload.get("template")
    if not isinstance(template, dict):
        raise HTTPException(status_code=400, detail="template strategy is required")
    return _service(db).generate_strategy(prompt, template)


@router.post("/explain-strategy")
def explain_strategy(payload: dict, db: Session = Depends(get_db)):
    prompt = payload.get("prompt", "explain strategy")
    strategy = payload.get("strategy")
    if not isinstance(strategy, dict):
        raise HTTPException(status_code=400, detail="strategy payload is required")
    return _service(db).explain_strategy(prompt, strategy)


@router.post("/improve-strategy")
def improve_strategy(payload: dict, db: Session = Depends(get_db)):
    prompt = payload.get("prompt", "improve strategy")
    strategy = payload.get("strategy")
    if not isinstance(strategy, dict):
        raise HTTPException(status_code=400, detail="strategy payload is required")
    backtest_summary = payload.get("backtest_summary")
    return _service(db).improve_strategy(prompt, strategy, backtest_summary)


@router.post("/generate-variants")
def generate_variants(payload: dict, db: Session = Depends(get_db)):
    prompt = payload.get("prompt", "generate variants")
    strategy = payload.get("strategy")
    if not isinstance(strategy, dict):
        raise HTTPException(status_code=400, detail="strategy payload is required")
    return _service(db).generate_variants(prompt, strategy)
