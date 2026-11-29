from __future__ import annotations

from datetime import datetime, timedelta, timezone

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.market_data_cache import MarketDataCacheEntry


class MarketDataCacheService:
    def __init__(self, db: Session):
        self.db = db

    def get(self, provider_name: str, symbol_ref: str, timeframe: str) -> MarketDataCacheEntry | None:
        stmt = select(MarketDataCacheEntry).where(
            MarketDataCacheEntry.provider_name == provider_name,
            MarketDataCacheEntry.symbol_ref == symbol_ref,
            MarketDataCacheEntry.timeframe == timeframe,
        )
        return self.db.scalar(stmt)

    def put(self, provider_name: str, symbol_ref: str, market_type: str, timeframe: str, payload_json: dict | list) -> MarketDataCacheEntry:
        entry = self.get(provider_name, symbol_ref, timeframe)
        now = datetime.now(timezone.utc)
        if entry is None:
            entry = MarketDataCacheEntry(
                provider_name=provider_name,
                symbol_ref=symbol_ref,
                market_type=market_type,
                timeframe=timeframe,
            )
            self.db.add(entry)
        entry.payload_json = payload_json
        entry.cache_status = "ready"
        entry.cached_at = now
        entry.expires_at = now + timedelta(minutes=15)
        self.db.commit()
        self.db.refresh(entry)
        return entry
