from __future__ import annotations

from sqlalchemy import JSON, Boolean, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base
from app.models.mixins import IntegerPrimaryKeyMixin, TimestampMixin


class ProviderConfiguration(IntegerPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "providers"

    provider_name: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    enabled: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    priority: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    market_types_supported: Mapped[list[str] | None] = mapped_column(JSON, nullable=True)
    timeframes_supported: Mapped[list[str] | None] = mapped_column(JSON, nullable=True)
    credential_reference: Mapped[str | None] = mapped_column(String(255), nullable=True)
    base_url_override: Mapped[str | None] = mapped_column(String(255), nullable=True)
    rate_limit_notes: Mapped[str | None] = mapped_column(Text, nullable=True)
