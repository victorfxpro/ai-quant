from __future__ import annotations

from sqlalchemy import JSON, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base
from app.models.mixins import IntegerPrimaryKeyMixin, TimestampMixin


class BotLogEntry(IntegerPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "bot_logs"

    paper_bot_id: Mapped[int] = mapped_column(ForeignKey("paper_bots.id"), nullable=False)
    paper_account_id: Mapped[int] = mapped_column(ForeignKey("paper_accounts.id"), nullable=False)
    level: Mapped[str] = mapped_column(String(16), nullable=False)
    event_type: Mapped[str] = mapped_column(String(64), nullable=False)
    message: Mapped[str] = mapped_column(Text, nullable=False)
    context_payload: Mapped[dict | list | None] = mapped_column(JSON, nullable=True)
