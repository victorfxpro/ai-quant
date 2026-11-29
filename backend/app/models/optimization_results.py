from __future__ import annotations

from sqlalchemy import JSON, ForeignKey, Integer
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base
from app.models.mixins import IntegerPrimaryKeyMixin


class OptimizationResult(IntegerPrimaryKeyMixin, Base):
    __tablename__ = "optimization_results"

    optimization_run_id: Mapped[int] = mapped_column(ForeignKey("optimization_runs.id"), nullable=False)
    parameter_set: Mapped[dict | list | None] = mapped_column(JSON, nullable=True)
    in_sample_metrics: Mapped[dict | None] = mapped_column(JSON, nullable=True)
    out_of_sample_metrics: Mapped[dict | None] = mapped_column(JSON, nullable=True)
    rank: Mapped[int | None] = mapped_column(Integer, nullable=True)
    overfitting_flags: Mapped[list | dict | None] = mapped_column(JSON, nullable=True)
