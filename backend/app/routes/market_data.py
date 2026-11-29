from __future__ import annotations

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.services.market_data_cache import MarketDataCacheService
from app.services.provider_service import ProviderService

router = APIRouter(prefix="/market-data", tags=["market-data"])


@router.get("/ohlcv")
def get_ohlcv(symbol: str, timeframe: str = Query(...), provider: str = "mock", limit: int = 100, market_type: str = "crypto", db: Session = Depends(get_db)):
    provider_service = ProviderService(db)
    provider_impl = provider_service.get_provider(provider)
    payload = provider_impl.get_ohlcv(symbol, timeframe, limit)
    cache = MarketDataCacheService(db)
    cache.put(provider, symbol, market_type, timeframe, payload)
    return payload


@router.get("/preview")
def preview_market_data(symbol: str, timeframe: str = Query(...), provider: str = "mock", market_type: str = "crypto", db: Session = Depends(get_db)):
    cache = MarketDataCacheService(db)
    cached = cache.get(provider, symbol, timeframe)
    if cached and cached.payload_json is not None:
        return {"source": "cache", "payload": cached.payload_json}

    provider_service = ProviderService(db)
    provider_impl = provider_service.get_provider(provider)
    payload = provider_impl.get_ohlcv(symbol, timeframe, limit=5)
    cache.put(provider, symbol, market_type, timeframe, payload)
    return {"source": "provider", "payload": payload}
