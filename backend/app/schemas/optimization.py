from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class ParameterRange(BaseModel):
    model_config = ConfigDict(extra="forbid")

    path: str = Field(min_length=1)
    kind: str = Field(default="float")
    values: list[int | float | str | bool] = Field(default_factory=list)


class OptimizationRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    strategy_version_id: int
    search_type: str = "grid"
    ranking_metric: str = "total_return"
    parameter_ranges: list[ParameterRange] = Field(default_factory=list)
    train_ratio: float = 0.7
    max_random_samples: int = 10


class OptimizationResultView(BaseModel):
    model_config = ConfigDict(extra="forbid")

    optimization_run_id: int
    rank: int | None = None
    parameter_set: dict | list | None = None
    in_sample_metrics: dict | None = None
    out_of_sample_metrics: dict | None = None
    overfitting_flags: list | dict | None = None
