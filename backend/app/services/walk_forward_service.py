from __future__ import annotations

from datetime import datetime, timezone

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.strategy_versions import StrategyVersion
from app.models.walk_forward_runs import WalkForwardRun
from app.optimization.walk_forward import WalkForwardAnalyzer
from app.schemas.walk_forward import WalkForwardRequest
from app.services.backtest_service import BacktestService


class WalkForwardService:
    def __init__(self, db: Session):
        self.db = db
        self.analyzer = WalkForwardAnalyzer(BacktestService(db))

    def run(self, request: WalkForwardRequest) -> dict:
        version = self.db.get(StrategyVersion, request.strategy_version_id)
        if version is None:
            raise ValueError(f"Strategy version {request.strategy_version_id} was not found")
        analysis = self.analyzer.analyze(request, version.strategy_json)
        run = WalkForwardRun(
            strategy_version_id=version.id,
            window_definition={
                "train_window": request.train_window,
                "test_window": request.test_window,
                "step": request.step,
            },
            ranking_metric=request.ranking_metric,
            segment_results=analysis["segment_results"],
            warnings=analysis["warnings"],
            completed_at=datetime.now(timezone.utc),
        )
        self.db.add(run)
        self.db.commit()
        self.db.refresh(run)
        return {
            "walk_forward_run_id": run.id,
            "segment_results": run.segment_results,
            "warnings": run.warnings,
            "ranking_metric": run.ranking_metric,
        }

    def list_runs(self) -> list[WalkForwardRun]:
        return list(self.db.scalars(select(WalkForwardRun).order_by(WalkForwardRun.created_at.desc())))

    def get_run(self, walk_forward_run_id: int) -> dict:
        run = self.db.get(WalkForwardRun, walk_forward_run_id)
        if run is None:
            raise ValueError(f"Walk-forward run {walk_forward_run_id} was not found")
        return {
            "id": run.id,
            "ranking_metric": run.ranking_metric,
            "segment_results": run.segment_results,
            "warnings": run.warnings,
        }
