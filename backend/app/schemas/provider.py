from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class ProviderConfigurationPayload(BaseModel):
    model_config = ConfigDict(extra="forbid")

    provider_name: str = Field(min_length=1, max_length=100)
    enabled: bool = True
    priority: int = 0
    market_types_supported: list[str] = Field(default_factory=list)
    timeframes_supported: list[str] = Field(default_factory=list)
    credential_reference: str | None = None
    base_url_override: str | None = None
    rate_limit_notes: str | None = None


class ProviderCapabilityView(BaseModel):
    provider: str
    markets: list[str]
    timeframes: list[str]


class ProviderHealthView(BaseModel):
    provider: str
    enabled: bool
    healthy: bool
    reason: str | None = None
