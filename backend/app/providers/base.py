from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any


class MarketDataProvider(ABC):
    provider_name: str = "base"

    @abstractmethod
    def search_symbols(self, query: str, market_type: str | None = None) -> list[dict[str, Any]]:
        raise NotImplementedError

    @abstractmethod
    def get_symbol_metadata(self, symbol: str) -> dict[str, Any]:
        raise NotImplementedError

    @abstractmethod
    def get_ohlcv(self, symbol: str, timeframe: str, limit: int = 100) -> list[dict[str, Any]]:
        raise NotImplementedError

    @abstractmethod
    def get_latest_price(self, symbol: str) -> dict[str, Any]:
        raise NotImplementedError

    @abstractmethod
    def get_supported_timeframes(self) -> list[str]:
        raise NotImplementedError

    @abstractmethod
    def get_supported_markets(self) -> list[str]:
        raise NotImplementedError

    def get_capabilities(self) -> dict[str, Any]:
        return {
            "provider": self.provider_name,
            "markets": self.get_supported_markets(),
            "timeframes": self.get_supported_timeframes(),
        }
