from __future__ import annotations

from datetime import datetime

from sqlalchemy import DateTime, Float, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base
from app.models.mixins import IntegerPrimaryKeyMixin


class BacktestTrade(IntegerPrimaryKeyMixin, Base):
    __tablename__ = "backtest_trades"

    backtest_id: Mapped[int] = mapped_column(ForeignKey("backtests.id"), nullable=False)
    symbol_ref: Mapped[str] = mapped_column(String(128), nullable=False)
    entry_time: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    exit_time: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    entry_price: Mapped[float] = mapped_column(Float, nullable=False, default=0.0)
    exit_price: Mapped[float] = mapped_column(Float, nullable=False, default=0.0)
    quantity: Mapped[float] = mapped_column(Float, nullable=False, default=0.0)
    fees: Mapped[float] = mapped_column(Float, nullable=False, default=0.0)
    slippage: Mapped[float] = mapped_column(Float, nullable=False, default=0.0)
    gross_pnl: Mapped[float] = mapped_column(Float, nullable=False, default=0.0)
    net_pnl: Mapped[float] = mapped_column(Float, nullable=False, default=0.0)
    return_pct: Mapped[float] = mapped_column(Float, nullable=False, default=0.0)
    holding_period: Mapped[str | None] = mapped_column(String(64), nullable=True)
