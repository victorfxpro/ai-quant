from __future__ import annotations

from datetime import datetime

from sqlalchemy import JSON, DateTime, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base
from app.models.mixins import IntegerPrimaryKeyMixin


class BacktestSignal(IntegerPrimaryKeyMixin, Base):
    __tablename__ = "backtest_signals"

    backtest_id: Mapped[int] = mapped_column(ForeignKey("backtests.id"), nullable=False)
    symbol_ref: Mapped[str] = mapped_column(String(128), nullable=False)
    timestamp: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    signal_type: Mapped[str] = mapped_column(String(32), nullable=False)
    rule_path: Mapped[str | None] = mapped_column(String(255), nullable=True)
    indicator_snapshot: Mapped[dict | list | None] = mapped_column(JSON, nullable=True)
    decision_summary: Mapped[str | None] = mapped_column(Text, nullable=True)
