from __future__ import annotations

from datetime import datetime

from sqlalchemy import DateTime, Float, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base
from app.models.mixins import IntegerPrimaryKeyMixin, TimestampMixin


class PaperTrade(IntegerPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "paper_trades"

    paper_account_id: Mapped[int] = mapped_column(ForeignKey("paper_accounts.id"), nullable=False)
    paper_bot_id: Mapped[int] = mapped_column(ForeignKey("paper_bots.id"), nullable=False)
    paper_order_id: Mapped[int] = mapped_column(ForeignKey("paper_orders.id"), nullable=False)
    symbol_ref: Mapped[str] = mapped_column(String(128), nullable=False)
    executed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    price: Mapped[float] = mapped_column(Float, nullable=False, default=0.0)
    quantity: Mapped[float] = mapped_column(Float, nullable=False, default=0.0)
    fees: Mapped[float] = mapped_column(Float, nullable=False, default=0.0)
    slippage: Mapped[float] = mapped_column(Float, nullable=False, default=0.0)
    realized_pnl_effect: Mapped[float] = mapped_column(Float, nullable=False, default=0.0)
