from __future__ import annotations

from enum import StrEnum

from pydantic import BaseModel, ConfigDict, Field


class MarketType(StrEnum):
    STOCK = "stock"
    ETF = "etf"
    CRYPTO = "crypto"
    FOREX = "forex"
    FUTURE = "future"
    COMMODITY = "commodity"
    INDEX = "index"
    OPTION = "option"


class TimeframeSchema(BaseModel):
    model_config = ConfigDict(extra="forbid")

    code: str = Field(min_length=1, max_length=16)
    label: str = Field(min_length=1, max_length=64)
    intraday: bool = False


class ProviderCapabilitiesSchema(BaseModel):
    model_config = ConfigDict(extra="forbid")

    provider: str = Field(min_length=1, max_length=100)
    markets: list[MarketType] = Field(default_factory=list)
    timeframes: list[TimeframeSchema] = Field(default_factory=list)


class SymbolMetadataSchema(BaseModel):
    model_config = ConfigDict(extra="forbid")

    symbol: str = Field(min_length=1, max_length=128)
    display_name: str = Field(min_length=1, max_length=255)
    provider: str = Field(min_length=1, max_length=100)
    market_type: MarketType
    exchange: str = Field(min_length=1, max_length=100)
    currency: str = Field(min_length=1, max_length=16)
    timezone: str = Field(min_length=1, max_length=64)
    tradable: bool
    supports_intraday: bool
    supports_shorting: bool | None = None
