from __future__ import annotations

from sqlalchemy import JSON, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base
from app.models.mixins import IntegerPrimaryKeyMixin


class StrategyVersion(IntegerPrimaryKeyMixin, Base):
    __tablename__ = "strategy_versions"

    strategy_id: Mapped[int] = mapped_column(ForeignKey("strategies.id"), nullable=False)
    version_number: Mapped[int] = mapped_column(Integer, nullable=False, default=1)
    strategy_json: Mapped[dict] = mapped_column(JSON, nullable=False)
    source_type: Mapped[str] = mapped_column(String(32), nullable=False, default="manual")
    validation_status: Mapped[str] = mapped_column(String(32), nullable=False, default="draft")
    validation_errors: Mapped[list | dict | None] = mapped_column(JSON, nullable=True)
    assumptions: Mapped[list | dict | None] = mapped_column(JSON, nullable=True)
    created_at: Mapped[str] = mapped_column(String(64), nullable=False)

    strategy = relationship("Strategy", back_populates="versions", foreign_keys=[strategy_id])
