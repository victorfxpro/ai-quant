from __future__ import annotations

from sqlalchemy.orm import Session

from app.models.ai_artifacts import AIArtifact


class AIArtifactService:
    def __init__(self, db: Session):
        self.db = db

    def create_artifact(
        self,
        artifact_type: str,
        input_prompt: str,
        output_json: dict | list | None,
        output_text: str | None,
        warnings: list | dict | None,
        assumptions: list | dict | None,
        validation_status: str,
        strategy_id: int | None = None,
    ) -> AIArtifact:
        artifact = AIArtifact(
            strategy_id=strategy_id,
            artifact_type=artifact_type,
            input_prompt=input_prompt,
            output_json=output_json,
            output_text=output_text,
            warnings=warnings,
            assumptions=assumptions,
            validation_status=validation_status,
        )
        self.db.add(artifact)
        self.db.flush()
        return artifact
