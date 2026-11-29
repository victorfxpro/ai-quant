from __future__ import annotations

from typing import Any

from app.providers.base import MarketDataProvider


class PolygonProvider(MarketDataProvider):
    provider_name = "polygon"

    def search_symbols(self, query: str, market_type: str | None = None) -> list[dict[str, Any]]:
        return [{
            "symbol": query.upper(),
            "display_name": f"{query.upper()} via polygon placeholder",
            "provider": self.provider_name,
            "market_type": market_type or "stock",
            "exchange": "POLYGON",
            "currency": "USD",
            "timezone": "America/New_York",
            "tradable": False,
            "supports_intraday": True,
            "supports_shorting": False,
        }] if query else []

    def get_symbol_metadata(self, symbol: str) -> dict[str, Any]:
        return self.search_symbols(symbol)[0]

    def get_ohlcv(self, symbol: str, timeframe: str, limit: int = 100) -> list[dict[str, Any]]:
        return []

    def get_latest_price(self, symbol: str) -> dict[str, Any]:
        return {"symbol": symbol, "price": 0.0, "provider": self.provider_name}

    def get_supported_timeframes(self) -> list[str]:
        return ["1m", "5m", "1h", "1d"]

    def get_supported_markets(self) -> list[str]:
        return ["stock", "etf", "option", "index"]
