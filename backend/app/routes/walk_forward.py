from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.walk_forward import WalkForwardRequest
from app.services.walk_forward_service import WalkForwardService

router = APIRouter(prefix="/walk-forward", tags=["walk-forward"])


@router.post("/run")
def run_walk_forward(payload: WalkForwardRequest, db: Session = Depends(get_db)):
    service = WalkForwardService(db)
    try:
        return service.run(payload)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.get("")
def list_walk_forward_runs(db: Session = Depends(get_db)):
    service = WalkForwardService(db)
    return [
        {
            "id": run.id,
            "ranking_metric": run.ranking_metric,
            "warnings": run.warnings,
        }
        for run in service.list_runs()
    ]


@router.get("/{walk_forward_run_id}")
def get_walk_forward_run(walk_forward_run_id: int, db: Session = Depends(get_db)):
    service = WalkForwardService(db)
    try:
        return service.get_run(walk_forward_run_id)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
