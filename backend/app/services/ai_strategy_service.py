from __future__ import annotations

from sqlalchemy.orm import Session

from app.ai.service import AIService
from app.services.ai_artifact_service import AIArtifactService
from app.services.strategy_validator import StrategyValidator


class AIStrategyService:
    def __init__(self, db: Session):
        self.db = db
        self.ai = AIService()
        self.artifacts = AIArtifactService(db)
        self.validator = StrategyValidator()

    def generate_strategy(self, prompt: str, template: dict) -> dict:
        result = self.ai.generate_strategy(prompt, template)
        validation = self.validator.validate(result["strategy"])
        result["validation"] = dict(validation)
        self.artifacts.create_artifact(
            artifact_type="generated_strategy",
            input_prompt=prompt,
            output_json=result["strategy"],
            output_text=None,
            warnings=result["warnings"],
            assumptions=result["assumptions"],
            validation_status="valid" if validation["valid"] else "invalid",
        )
        self.db.commit()
        return result

    def explain_strategy(self, prompt: str, strategy: dict) -> dict:
        result = self.ai.explain_strategy(strategy)
        self.artifacts.create_artifact(
            artifact_type="strategy_explanation",
            input_prompt=prompt,
            output_json=None,
            output_text=result["explanation"],
            warnings=result["warnings"],
            assumptions=result["assumptions"],
            validation_status="n/a",
        )
        self.db.commit()
        return result

    def improve_strategy(self, prompt: str, strategy: dict, backtest_summary: dict | None = None) -> dict:
        result = self.ai.improve_strategy(strategy, backtest_summary)
        self.artifacts.create_artifact(
            artifact_type="strategy_improvement",
            input_prompt=prompt,
            output_json=None,
            output_text="\n".join(result["improvements"]),
            warnings=result["warnings"],
            assumptions=result["assumptions"],
            validation_status="n/a",
        )
        self.db.commit()
        return result

    def generate_variants(self, prompt: str, strategy: dict) -> dict:
        result = self.ai.generate_variants(strategy)
        variant_validations = [dict(self.validator.validate(variant)) for variant in result["variants"]]
        self.artifacts.create_artifact(
            artifact_type="strategy_variants",
            input_prompt=prompt,
            output_json=result["variants"],
            output_text=None,
            warnings=result["warnings"],
            assumptions=result["assumptions"],
            validation_status="valid" if all(item["valid"] for item in variant_validations) else "invalid",
        )
        self.db.commit()
        result["validation"] = variant_validations
        return result
