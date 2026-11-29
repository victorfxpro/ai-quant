from __future__ import annotations

from typing import Any

from app.providers.base import MarketDataProvider


class CCXTProvider(MarketDataProvider):
    provider_name = "ccxt"

    def search_symbols(self, query: str, market_type: str | None = None) -> list[dict[str, Any]]:
        return [{
            "symbol": query.upper(),
            "display_name": f"{query.upper()} via ccxt",
            "provider": self.provider_name,
            "market_type": market_type or "crypto",
            "exchange": "BINANCE",
            "currency": "USD",
            "timezone": "UTC",
            "tradable": True,
            "supports_intraday": True,
            "supports_shorting": True,
        }] if query else []

    def get_symbol_metadata(self, symbol: str) -> dict[str, Any]:
        return self.search_symbols(symbol)[0]

    def get_ohlcv(self, symbol: str, timeframe: str, limit: int = 100) -> list[dict[str, Any]]:
        return [{"symbol": symbol, "timeframe": timeframe, "close": 200.0 + index} for index in range(limit)]

    def get_latest_price(self, symbol: str) -> dict[str, Any]:
        return {"symbol": symbol, "price": 202.5, "provider": self.provider_name}

    def get_supported_timeframes(self) -> list[str]:
        return ["1m", "5m", "15m", "1h", "4h", "1d"]

    def get_supported_markets(self) -> list[str]:
        return ["crypto"]
