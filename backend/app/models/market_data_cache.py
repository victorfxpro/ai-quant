from __future__ import annotations

from datetime import datetime

from sqlalchemy import JSON, DateTime, String
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base
from app.models.mixins import IntegerPrimaryKeyMixin, TimestampMixin


class MarketDataCacheEntry(IntegerPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "market_data_cache"

    provider_name: Mapped[str] = mapped_column(String(100), nullable=False)
    symbol_ref: Mapped[str] = mapped_column(String(128), nullable=False)
    market_type: Mapped[str] = mapped_column(String(32), nullable=False)
    timeframe: Mapped[str] = mapped_column(String(32), nullable=False)
    data_start: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    data_end: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    payload_json: Mapped[dict | list | None] = mapped_column(JSON, nullable=True)
    cache_status: Mapped[str] = mapped_column(String(32), nullable=False, default="ready")
    cached_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    expires_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
