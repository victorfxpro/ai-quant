from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class WalkForwardRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    strategy_version_id: int
    ranking_metric: str = "total_return"
    train_window: int = Field(default=20, gt=1)
    test_window: int = Field(default=10, gt=0)
    step: int = Field(default=10, gt=0)


class WalkForwardResultView(BaseModel):
    model_config = ConfigDict(extra="forbid")

    walk_forward_run_id: int
    ranking_metric: str
    segment_results: list[dict]
    warnings: list[str] = Field(default_factory=list)
