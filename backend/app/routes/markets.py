from __future__ import annotations

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.services.provider_service import ProviderService

router = APIRouter(prefix="/markets", tags=["markets"])


@router.get("/search")
def search_symbols(query: str = Query(..., min_length=1), market_type: str | None = None, provider: str = "mock", db: Session = Depends(get_db)):
    service = ProviderService(db)
    provider_impl = service.get_provider(provider)
    return provider_impl.search_symbols(query, market_type)


@router.get("/metadata")
def get_symbol_metadata(symbol: str, provider: str = "mock", db: Session = Depends(get_db)):
    service = ProviderService(db)
    provider_impl = service.get_provider(provider)
    return provider_impl.get_symbol_metadata(symbol)
