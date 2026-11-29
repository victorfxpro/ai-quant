from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class BacktestRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    strategy_id: int | None = None
    strategy_version_id: int | None = None
    provider_name: str = Field(min_length=1)
    market_scope: dict | list | None = None
    symbol: str | None = None
    timeframe: str = Field(min_length=1)
    initial_capital: float = 10000.0
    benchmark_symbol: str | None = None
    mode: str = "single_asset"
    allow_short: bool = False
    fees_bps: float = 0.0
    slippage_bps: float = 0.0
    spread_bps: float = 0.0


class BacktestResponse(BaseModel):
    model_config = ConfigDict(extra="forbid")

    backtest_id: int
    status: str
    summary_metrics: dict | None = None
    warnings: list | dict | None = None
