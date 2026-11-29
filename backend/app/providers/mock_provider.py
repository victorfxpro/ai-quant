from __future__ import annotations

from typing import Any

from app.providers.base import MarketDataProvider


class MockProvider(MarketDataProvider):
    provider_name = "mock"

    def search_symbols(self, query: str, market_type: str | None = None) -> list[dict[str, Any]]:
        result = {
            "symbol": "MOCK-USD",
            "display_name": "Mock Asset / USD",
            "provider": self.provider_name,
            "market_type": market_type or "crypto",
            "exchange": "MOCKX",
            "currency": "USD",
            "timezone": "UTC",
            "tradable": True,
            "supports_intraday": True,
            "supports_shorting": False,
        }
        return [result] if query else []

    def get_symbol_metadata(self, symbol: str) -> dict[str, Any]:
        return {
            "symbol": symbol,
            "display_name": "Mock Asset / USD",
            "provider": self.provider_name,
            "market_type": "crypto",
            "exchange": "MOCKX",
            "currency": "USD",
            "timezone": "UTC",
            "tradable": True,
            "supports_intraday": True,
            "supports_shorting": False,
        }

    def get_ohlcv(self, symbol: str, timeframe: str, limit: int = 100) -> list[dict[str, Any]]:
        return [
            {
                "symbol": symbol,
                "timeframe": timeframe,
                "open": 100.0 + index,
                "high": 101.0 + index,
                "low": 99.0 + index,
                "close": 100.5 + index,
                "adjusted_close": 100.5 + index,
                "volume": 1_000 + index,
            }
            for index in range(limit)
        ]

    def get_latest_price(self, symbol: str) -> dict[str, Any]:
        return {"symbol": symbol, "price": 123.45, "provider": self.provider_name}

    def get_supported_timeframes(self) -> list[str]:
        return ["1m", "5m", "1h", "1d"]

    def get_supported_markets(self) -> list[str]:
        return ["crypto", "stock", "etf"]
