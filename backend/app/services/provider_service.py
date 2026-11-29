from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.providers import ProviderConfiguration
from app.providers.base import MarketDataProvider
from app.providers.ccxt_provider import CCXTProvider
from app.providers.mock_provider import MockProvider
from app.providers.polygon_provider import PolygonProvider
from app.providers.registry import provider_registry
from app.providers.twelve_data_provider import TwelveDataProvider
from app.providers.yfinance_provider import YFinanceProvider
from app.schemas.provider import ProviderConfigurationPayload, ProviderHealthView


for provider in (MockProvider(), YFinanceProvider(), CCXTProvider(), TwelveDataProvider(), PolygonProvider()):
    try:
        provider_registry.register(provider)
    except Exception:
        pass


class ProviderService:
    def __init__(self, db: Session):
        self.db = db

    def list_configurations(self) -> list[ProviderConfiguration]:
        return list(self.db.scalars(select(ProviderConfiguration).order_by(ProviderConfiguration.priority.desc(), ProviderConfiguration.provider_name)))

    def upsert_configuration(self, payload: ProviderConfigurationPayload) -> ProviderConfiguration:
        config = self.db.scalar(select(ProviderConfiguration).where(ProviderConfiguration.provider_name == payload.provider_name))
        if config is None:
            config = ProviderConfiguration(provider_name=payload.provider_name)
            self.db.add(config)
        config.enabled = payload.enabled
        config.priority = payload.priority
        config.market_types_supported = payload.market_types_supported
        config.timeframes_supported = payload.timeframes_supported
        config.credential_reference = payload.credential_reference
        config.base_url_override = payload.base_url_override
        config.rate_limit_notes = payload.rate_limit_notes
        self.db.commit()
        self.db.refresh(config)
        return config

    def enabled_providers(self) -> list[MarketDataProvider]:
        configs = self.list_configurations()
        return provider_registry.enabled(configs)

    def provider_health(self) -> list[ProviderHealthView]:
        health: list[ProviderHealthView] = []
        for config in self.list_configurations():
            healthy = config.provider_name in provider_registry.list_names()
            reason = None if healthy else "Provider implementation is not registered"
            health.append(ProviderHealthView(provider=config.provider_name, enabled=config.enabled, healthy=healthy, reason=reason))
        return health

    def get_provider(self, provider_name: str) -> MarketDataProvider:
        return provider_registry.get(provider_name)
