from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.services.strategy_io import StrategyIOService
from app.services.strategy_service import StrategyService

router = APIRouter(prefix="/strategies", tags=["strategies"])


def _value_error_to_http(exc: ValueError) -> HTTPException:
    return HTTPException(status_code=400, detail=exc.args[0])


@router.get("")
def list_strategies(db: Session = Depends(get_db)):
    service = StrategyService(db)
    return [service.serialize_strategy(strategy) for strategy in service.list_strategies()]


@router.post("")
def create_strategy(payload: dict, db: Session = Depends(get_db)):
    service = StrategyService(db)
    try:
        return service.create_strategy(payload)
    except ValueError as exc:
        raise _value_error_to_http(exc) from exc


@router.get("/{strategy_id}")
def get_strategy(strategy_id: int, db: Session = Depends(get_db)):
    service = StrategyService(db)
    try:
        return service.serialize_strategy(service.get_strategy_or_raise(strategy_id))
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.put("/{strategy_id}")
def update_strategy(strategy_id: int, payload: dict, db: Session = Depends(get_db)):
    service = StrategyService(db)
    try:
        return service.update_strategy(strategy_id, payload)
    except ValueError as exc:
        raise _value_error_to_http(exc) from exc


@router.delete("/{strategy_id}", status_code=204)
def delete_strategy(strategy_id: int, db: Session = Depends(get_db)):
    service = StrategyService(db)
    try:
        service.delete_strategy(strategy_id)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.post("/{strategy_id}/duplicate")
def duplicate_strategy(strategy_id: int, db: Session = Depends(get_db)):
    service = StrategyService(db)
    try:
        return service.duplicate_strategy(strategy_id)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.get("/{strategy_id}/export")
def export_strategy(strategy_id: int, db: Session = Depends(get_db)):
    service = StrategyIOService(db)
    try:
        return service.export_strategy(strategy_id)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.post("/import")
def import_strategy(payload: dict, db: Session = Depends(get_db)):
    service = StrategyIOService(db)
    try:
        return service.import_strategy(payload)
    except ValueError as exc:
        raise _value_error_to_http(exc) from exc


@router.post("/validate")
def validate_strategy(payload: dict, db: Session = Depends(get_db)):
    service = StrategyService(db)
    return service.validate_strategy(payload)
