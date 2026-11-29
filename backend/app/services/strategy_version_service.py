from __future__ import annotations

from datetime import datetime, timezone

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.strategy_versions import StrategyVersion


class StrategyVersionService:
    def __init__(self, db: Session):
        self.db = db

    def next_version_number(self, strategy_id: int) -> int:
        versions = list(
            self.db.scalars(
                select(StrategyVersion).where(StrategyVersion.strategy_id == strategy_id)
            )
        )
        if not versions:
            return 1
        return max(version.version_number for version in versions) + 1

    def create_version(
        self,
        strategy_id: int,
        strategy_json: dict,
        validation_status: str,
        validation_errors: list | dict | None,
        assumptions: list | dict | None,
        source_type: str = "manual",
    ) -> StrategyVersion:
        version = StrategyVersion(
            strategy_id=strategy_id,
            version_number=self.next_version_number(strategy_id),
            strategy_json=strategy_json,
            source_type=source_type,
            validation_status=validation_status,
            validation_errors=validation_errors,
            assumptions=assumptions,
            created_at=datetime.now(timezone.utc).isoformat(),
        )
        self.db.add(version)
        self.db.flush()
        return version
