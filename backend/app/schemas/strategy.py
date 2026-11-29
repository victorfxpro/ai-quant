from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator

from app.schemas.market import MarketType


COMPARISON_OPERATORS = {
    "gt",
    "lt",
    "gte",
    "lte",
    "eq",
    "neq",
    "crosses_above",
    "crosses_below",
    "between",
    "outside_range",
    "rising",
    "falling",
    "pct_change_above",
    "pct_change_below",
}

SUPPORTED_INDICATORS = {
    "open",
    "high",
    "low",
    "close",
    "adjusted_close",
    "volume",
    "sma",
    "ema",
    "wma",
    "rsi",
    "macd",
    "bollinger_bands",
    "atr",
    "adx",
    "stochastic",
    "vwap",
    "obv",
    "roc",
    "momentum",
    "donchian_channels",
    "keltner_channels",
    "supertrend",
    "rolling_volatility",
    "rolling_high",
    "rolling_low",
    "percent_change",
    "z_score",
}

SUPPORTED_TIMEFRAMES = {"1m", "5m", "15m", "1h", "4h", "1d", "1wk"}
SUPPORTED_PROVIDERS = {"mock", "yfinance", "ccxt", "twelve_data", "polygon"}
SUPPORTED_RISK_KEYS = {
    "position_sizing_mode",
    "max_daily_loss",
    "max_drawdown_kill_switch",
    "max_open_positions",
    "max_exposure_per_asset",
    "max_exposure_per_market",
    "stop_loss",
    "take_profit",
    "trailing_stop",
    "trade_cooldown",
}


class IndicatorRef(BaseModel):
    model_config = ConfigDict(extra="forbid")

    kind: Literal["indicator"] = "indicator"
    name: str = Field(min_length=1)
    params: dict[str, int | float | str | bool] = Field(default_factory=dict)


class NumberRef(BaseModel):
    model_config = ConfigDict(extra="forbid")

    kind: Literal["number"] = "number"
    value: float


class PriceRef(BaseModel):
    model_config = ConfigDict(extra="forbid")

    kind: Literal["price"] = "price"
    field: Literal["open", "high", "low", "close", "adjusted_close", "volume"]


Operand = IndicatorRef | NumberRef | PriceRef


class Condition(BaseModel):
    model_config = ConfigDict(extra="forbid")

    left: Operand
    operator: str
    right: Operand | list[Operand]


class RuleGroup(BaseModel):
    model_config = ConfigDict(extra="forbid")

    logic: Literal["AND", "OR"]
    conditions: list[Condition] = Field(default_factory=list)
    groups: list["RuleGroup"] = Field(default_factory=list)


class MarketUniverse(BaseModel):
    model_config = ConfigDict(extra="forbid")

    market_type: MarketType
    symbols: list[str] = Field(min_length=1)
    provider: str
    timeframe: str


class RiskConfig(BaseModel):
    model_config = ConfigDict(extra="forbid")

    settings: dict[str, int | float | str | bool] = Field(default_factory=dict)


class PortfolioConfig(BaseModel):
    model_config = ConfigDict(extra="forbid")

    max_positions: int | None = None
    rebalance: bool = False
    allocation_mode: str = "equal_weight"


class ExecutionConfig(BaseModel):
    model_config = ConfigDict(extra="forbid")

    mode: Literal["backtest", "paper"] = "backtest"
    allow_short: bool = False
    fees_bps: float = 0.0
    slippage_bps: float = 0.0


class StrategyDefinition(BaseModel):
    model_config = ConfigDict(extra="forbid")

    schema_version: str = Field(min_length=1)
    name: str = Field(min_length=1)
    description: str = Field(min_length=1)
    market_universe: MarketUniverse
    entry_rule_groups: list[RuleGroup] = Field(min_length=1)
    exit_rule_groups: list[RuleGroup] = Field(min_length=1)
    indicators: list[IndicatorRef] = Field(default_factory=list)
    risk_config: RiskConfig = Field(default_factory=RiskConfig)
    portfolio_config: PortfolioConfig = Field(default_factory=PortfolioConfig)
    execution_config: ExecutionConfig = Field(default_factory=ExecutionConfig)
    metadata: dict[str, str | int | float | bool] = Field(default_factory=dict)

    @model_validator(mode="after")
    def validate_supported_values(self) -> "StrategyDefinition":
        if self.market_universe.provider not in SUPPORTED_PROVIDERS:
            raise ValueError(f"Unsupported provider: {self.market_universe.provider}")
        if self.market_universe.timeframe not in SUPPORTED_TIMEFRAMES:
            raise ValueError(f"Unsupported timeframe: {self.market_universe.timeframe}")
        for indicator in self.indicators:
            if indicator.name not in SUPPORTED_INDICATORS:
                raise ValueError(f"Unsupported indicator: {indicator.name}")
        for group in [*self.entry_rule_groups, *self.exit_rule_groups]:
            self._validate_group(group)
        for key in self.risk_config.settings:
            if key not in SUPPORTED_RISK_KEYS:
                raise ValueError(f"Unsupported risk setting: {key}")
        return self

    def _validate_group(self, group: RuleGroup) -> None:
        for condition in group.conditions:
            if condition.operator not in COMPARISON_OPERATORS:
                raise ValueError(f"Unsupported operator: {condition.operator}")
            self._validate_operand(condition.left)
            if isinstance(condition.right, list):
                for operand in condition.right:
                    self._validate_operand(operand)
            else:
                self._validate_operand(condition.right)
        for nested in group.groups:
            self._validate_group(nested)

    def _validate_operand(self, operand: Operand) -> None:
        if isinstance(operand, IndicatorRef) and operand.name not in SUPPORTED_INDICATORS:
            raise ValueError(f"Unsupported indicator operand: {operand.name}")


RuleGroup.model_rebuild()
