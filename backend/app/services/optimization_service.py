from __future__ import annotations

from datetime import datetime, timezone

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.optimization_results import OptimizationResult
from app.models.optimization_runs import OptimizationRun
from app.models.strategy_versions import StrategyVersion
from app.optimization.parameter_space import ParameterSpaceDiscovery
from app.optimization.search import OptimizationSearch
from app.schemas.optimization import OptimizationRequest
from app.services.backtest_service import BacktestService


class OptimizationService:
    def __init__(self, db: Session):
        self.db = db
        self.parameter_space = ParameterSpaceDiscovery()
        self.search = OptimizationSearch(BacktestService(db))

    def run(self, request: OptimizationRequest) -> dict:
        version = self.db.get(StrategyVersion, request.strategy_version_id)
        if version is None:
            raise ValueError(f"Strategy version {request.strategy_version_id} was not found")
        discovered = self.parameter_space.discover(version.strategy_json)
        candidate_ranges = request.parameter_ranges or discovered[:5]
        run = OptimizationRun(
            strategy_version_id=version.id,
            search_type=request.search_type,
            ranking_metric=request.ranking_metric,
            parameter_space=[item.model_dump() for item in candidate_ranges],
            train_test_policy={"train_ratio": request.train_ratio},
            status="completed",
            warnings=[],
            completed_at=datetime.now(timezone.utc),
        )
        self.db.add(run)
        self.db.flush()
        if request.search_type == "random":
            results = self.search.random_search(request, version.strategy_json, candidate_ranges)
        else:
            results = self.search.grid_search(request, version.strategy_json, candidate_ranges)
        for result in results:
            self.db.add(
                OptimizationResult(
                    optimization_run_id=run.id,
                    parameter_set=result["parameter_set"],
                    in_sample_metrics=result["in_sample_metrics"],
                    out_of_sample_metrics=result["out_of_sample_metrics"],
                    rank=result["rank"],
                    overfitting_flags=result["overfitting_flags"],
                )
            )
        self.db.commit()
        self.db.refresh(run)
        return {
            "optimization_run_id": run.id,
            "status": run.status,
            "results": results,
            "parameter_space": [item.model_dump() for item in candidate_ranges],
        }

    def list_runs(self) -> list[OptimizationRun]:
        return list(self.db.scalars(select(OptimizationRun).order_by(OptimizationRun.created_at.desc())))

    def get_run(self, optimization_run_id: int) -> dict:
        run = self.db.get(OptimizationRun, optimization_run_id)
        if run is None:
            raise ValueError(f"Optimization run {optimization_run_id} was not found")
        results = list(
            self.db.scalars(
                select(OptimizationResult).where(OptimizationResult.optimization_run_id == run.id).order_by(OptimizationResult.rank.asc())
            )
        )
        return {
            "id": run.id,
            "status": run.status,
            "ranking_metric": run.ranking_metric,
            "search_type": run.search_type,
            "parameter_space": run.parameter_space,
            "results": [
                {
                    "rank": item.rank,
                    "parameter_set": item.parameter_set,
                    "in_sample_metrics": item.in_sample_metrics,
                    "out_of_sample_metrics": item.out_of_sample_metrics,
                    "overfitting_flags": item.overfitting_flags,
                }
                for item in results
            ],
        }
