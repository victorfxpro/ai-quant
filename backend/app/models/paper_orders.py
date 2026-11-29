from __future__ import annotations

from datetime import datetime

from sqlalchemy import JSON, DateTime, Float, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base
from app.models.mixins import IntegerPrimaryKeyMixin, TimestampMixin


class PaperOrder(IntegerPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "paper_orders"

    paper_account_id: Mapped[int] = mapped_column(ForeignKey("paper_accounts.id"), nullable=False)
    paper_bot_id: Mapped[int] = mapped_column(ForeignKey("paper_bots.id"), nullable=False)
    symbol_ref: Mapped[str] = mapped_column(String(128), nullable=False)
    order_type: Mapped[str] = mapped_column(String(32), nullable=False)
    side: Mapped[str] = mapped_column(String(16), nullable=False)
    quantity: Mapped[float] = mapped_column(Float, nullable=False, default=0.0)
    requested_price: Mapped[float | None] = mapped_column(Float, nullable=True)
    filled_price: Mapped[float | None] = mapped_column(Float, nullable=True)
    status: Mapped[str] = mapped_column(String(32), nullable=False, default="pending")
    submitted_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    filled_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    risk_check_snapshot: Mapped[dict | list | None] = mapped_column(JSON, nullable=True)
