from __future__ import annotations

from app.schemas.market import MarketType, SymbolMetadataSchema


class SymbolNormalizationService:
    def normalize(self, payload: dict) -> SymbolMetadataSchema:
        market_type = payload.get("market_type", MarketType.STOCK)
        if isinstance(market_type, str):
            market_type = MarketType(market_type)

        return SymbolMetadataSchema(
            symbol=payload["symbol"],
            display_name=payload.get("display_name", payload["symbol"]),
            provider=payload["provider"],
            market_type=market_type,
            exchange=payload.get("exchange", "UNKNOWN"),
            currency=payload.get("currency", "USD"),
            timezone=payload.get("timezone", "UTC"),
            tradable=bool(payload.get("tradable", False)),
            supports_intraday=bool(payload.get("supports_intraday", False)),
            supports_shorting=payload.get("supports_shorting"),
        )
