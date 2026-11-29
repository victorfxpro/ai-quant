from __future__ import annotations

from sqlalchemy import delete, select
from sqlalchemy.orm import Session

from app.models.ai_artifacts import AIArtifact
from app.models.strategies import Strategy
from app.models.strategy_versions import StrategyVersion
from app.services.strategy_version_service import StrategyVersionService
from app.services.strategy_validator import StrategyValidator


class StrategyService:
    def __init__(self, db: Session):
        self.db = db
        self.validator = StrategyValidator()
        self.version_service = StrategyVersionService(db)

    def list_strategies(self) -> list[Strategy]:
        return list(self.db.scalars(select(Strategy).order_by(Strategy.updated_at.desc())))

    def get_strategy_or_raise(self, strategy_id: int) -> Strategy:
        strategy = self.db.get(Strategy, strategy_id)
        if strategy is None:
            raise ValueError(f"Strategy {strategy_id} was not found")
        return strategy

    def get_current_version(self, strategy: Strategy) -> StrategyVersion:
        if strategy.current_version_id is None:
            raise ValueError(f"Strategy {strategy.id} has no current version")
        version = self.db.get(StrategyVersion, strategy.current_version_id)
        if version is None:
            raise ValueError(f"Strategy {strategy.id} has an invalid current version")
        return version

    def create_strategy(self, payload: dict, source_type: str = "manual") -> dict:
        validation = self.validator.validate(payload)
        if not validation["valid"]:
            raise ValueError(validation["errors"])

        strategy = Strategy(
            name=payload["name"],
            description=payload["description"],
            schema_version=payload["schema_version"],
            status="valid",
        )
        self.db.add(strategy)
        self.db.flush()

        version = self.version_service.create_version(
            strategy_id=strategy.id,
            strategy_json=validation["strategy"],
            validation_status="valid",
            validation_errors=[],
            assumptions=payload.get("metadata", {}),
            source_type=source_type,
        )
        strategy.current_version_id = version.id
        self.db.commit()
        self.db.refresh(strategy)
        return self.serialize_strategy(strategy)

    def update_strategy(self, strategy_id: int, payload: dict) -> dict:
        validation = self.validator.validate(payload)
        if not validation["valid"]:
            raise ValueError(validation["errors"])

        strategy = self.get_strategy_or_raise(strategy_id)
        strategy.name = payload["name"]
        strategy.description = payload["description"]
        strategy.schema_version = payload["schema_version"]
        strategy.status = "valid"

        version = self.version_service.create_version(
            strategy_id=strategy.id,
            strategy_json=validation["strategy"],
            validation_status="valid",
            validation_errors=[],
            assumptions=payload.get("metadata", {}),
        )
        strategy.current_version_id = version.id
        self.db.commit()
        self.db.refresh(strategy)
        return self.serialize_strategy(strategy)

    def delete_strategy(self, strategy_id: int) -> None:
        strategy = self.get_strategy_or_raise(strategy_id)
        self.db.execute(delete(AIArtifact).where(AIArtifact.strategy_id == strategy.id))
        self.db.execute(delete(StrategyVersion).where(StrategyVersion.strategy_id == strategy.id))
        self.db.delete(strategy)
        self.db.commit()

    def duplicate_strategy(self, strategy_id: int) -> dict:
        strategy = self.get_strategy_or_raise(strategy_id)
        current_version = self.get_current_version(strategy)
        duplicated_payload = dict(current_version.strategy_json)
        duplicated_payload["name"] = f"{duplicated_payload['name']} Copy"
        return self.create_strategy(duplicated_payload, source_type="duplicate")

    def validate_strategy(self, payload: dict) -> dict:
        return dict(self.validator.validate(payload))

    def serialize_strategy(self, strategy: Strategy) -> dict:
        current_version = self.get_current_version(strategy)
        return {
            "id": strategy.id,
            "name": strategy.name,
            "description": strategy.description,
            "schema_version": strategy.schema_version,
            "status": strategy.status,
            "current_version_id": strategy.current_version_id,
            "strategy": current_version.strategy_json,
            "validation_status": current_version.validation_status,
            "validation_errors": current_version.validation_errors,
            "assumptions": current_version.assumptions,
        }
