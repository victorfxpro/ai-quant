from __future__ import annotations

from sqlalchemy.orm import Session

from app.services.strategy_service import StrategyService


class StrategyIOService:
    def __init__(self, db: Session):
        self.db = db
        self.strategy_service = StrategyService(db)

    def export_strategy(self, strategy_id: int) -> dict:
        strategy = self.strategy_service.get_strategy_or_raise(strategy_id)
        current_version = self.strategy_service.get_current_version(strategy)
        return {
            "strategy_id": strategy.id,
            "name": strategy.name,
            "schema_version": strategy.schema_version,
            "status": strategy.status,
            "strategy": current_version.strategy_json,
        }

    def import_strategy(self, payload: dict) -> dict:
        strategy_payload = payload.get("strategy", payload)
        return self.strategy_service.create_strategy(strategy_payload, source_type="import")
