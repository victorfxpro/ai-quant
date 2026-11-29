from __future__ import annotations

from collections.abc import Iterable

from app.models.providers import ProviderConfiguration
from app.providers.base import MarketDataProvider


class ProviderRegistry:
    def __init__(self) -> None:
        self._providers: dict[str, MarketDataProvider] = {}

    def register(self, provider: MarketDataProvider) -> None:
        self._providers[provider.provider_name] = provider

    def get(self, provider_name: str) -> MarketDataProvider:
        try:
            return self._providers[provider_name]
        except KeyError as exc:
            raise KeyError(f"Provider '{provider_name}' is not registered") from exc

    def list_names(self) -> list[str]:
        return sorted(self._providers)

    def enabled(self, configs: Iterable[ProviderConfiguration]) -> list[MarketDataProvider]:
        enabled_names = {config.provider_name for config in configs if config.enabled}
        return [self._providers[name] for name in self.list_names() if name in enabled_names]


provider_registry = ProviderRegistry()
