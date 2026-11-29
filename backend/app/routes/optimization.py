from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.optimization import OptimizationRequest
from app.services.optimization_service import OptimizationService

router = APIRouter(prefix="/optimization", tags=["optimization"])


@router.post("/run")
def run_optimization(payload: OptimizationRequest, db: Session = Depends(get_db)):
    service = OptimizationService(db)
    try:
        return service.run(payload)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.get("")
def list_optimizations(db: Session = Depends(get_db)):
    service = OptimizationService(db)
    return [
        {
            "id": run.id,
            "status": run.status,
            "ranking_metric": run.ranking_metric,
            "search_type": run.search_type,
        }
        for run in service.list_runs()
    ]


@router.get("/{optimization_run_id}")
def get_optimization(optimization_run_id: int, db: Session = Depends(get_db)):
    service = OptimizationService(db)
    try:
        return service.get_run(optimization_run_id)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
