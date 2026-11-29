from __future__ import annotations

from datetime import datetime

from sqlalchemy import JSON, DateTime, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base
from app.models.mixins import IntegerPrimaryKeyMixin, TimestampMixin


class WalkForwardRun(IntegerPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "walk_forward_runs"

    strategy_version_id: Mapped[int] = mapped_column(ForeignKey("strategy_versions.id"), nullable=False)
    window_definition: Mapped[dict | list | None] = mapped_column(JSON, nullable=True)
    ranking_metric: Mapped[str] = mapped_column(String(64), nullable=False)
    segment_results: Mapped[dict | list | None] = mapped_column(JSON, nullable=True)
    warnings: Mapped[list | dict | None] = mapped_column(JSON, nullable=True)
    completed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
