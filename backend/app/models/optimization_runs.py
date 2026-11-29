from __future__ import annotations

from datetime import datetime

from sqlalchemy import JSON, DateTime, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base
from app.models.mixins import IntegerPrimaryKeyMixin, TimestampMixin


class OptimizationRun(IntegerPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "optimization_runs"

    strategy_version_id: Mapped[int] = mapped_column(ForeignKey("strategy_versions.id"), nullable=False)
    search_type: Mapped[str] = mapped_column(String(32), nullable=False)
    ranking_metric: Mapped[str] = mapped_column(String(64), nullable=False)
    parameter_space: Mapped[dict | list | None] = mapped_column(JSON, nullable=True)
    train_test_policy: Mapped[dict | list | None] = mapped_column(JSON, nullable=True)
    status: Mapped[str] = mapped_column(String(32), nullable=False, default="queued")
    warnings: Mapped[list | dict | None] = mapped_column(JSON, nullable=True)
    completed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
