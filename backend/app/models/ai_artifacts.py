from __future__ import annotations

from sqlalchemy import JSON, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base
from app.models.mixins import IntegerPrimaryKeyMixin, TimestampMixin


class AIArtifact(IntegerPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "ai_artifacts"

    strategy_id: Mapped[int | None] = mapped_column(ForeignKey("strategies.id"), nullable=True)
    artifact_type: Mapped[str] = mapped_column(String(32), nullable=False)
    input_prompt: Mapped[str] = mapped_column(Text, nullable=False)
    output_json: Mapped[dict | list | None] = mapped_column(JSON, nullable=True)
    output_text: Mapped[str | None] = mapped_column(Text, nullable=True)
    warnings: Mapped[list | dict | None] = mapped_column(JSON, nullable=True)
    assumptions: Mapped[list | dict | None] = mapped_column(JSON, nullable=True)
    validation_status: Mapped[str] = mapped_column(String(32), nullable=False, default="pending")
