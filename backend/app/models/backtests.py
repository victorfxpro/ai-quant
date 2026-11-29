from __future__ import annotations

from datetime import datetime

from sqlalchemy import JSON, DateTime, Float, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base
from app.models.mixins import IntegerPrimaryKeyMixin, TimestampMixin


class BacktestRun(IntegerPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "backtests"

    strategy_version_id: Mapped[int] = mapped_column(ForeignKey("strategy_versions.id"), nullable=False)
    provider_name: Mapped[str] = mapped_column(String(100), nullable=False)
    market_scope: Mapped[dict | list | None] = mapped_column(JSON, nullable=True)
    date_range_start: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    date_range_end: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    initial_capital: Mapped[float] = mapped_column(Float, nullable=False, default=0.0)
    benchmark_symbol: Mapped[str | None] = mapped_column(String(128), nullable=True)
    status: Mapped[str] = mapped_column(String(32), nullable=False, default="queued")
    summary_metrics: Mapped[dict | None] = mapped_column(JSON, nullable=True)
    assumptions: Mapped[dict | list | None] = mapped_column(JSON, nullable=True)
    warnings: Mapped[list | dict | None] = mapped_column(JSON, nullable=True)
    completed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
