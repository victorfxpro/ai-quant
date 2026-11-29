from __future__ import annotations

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.provider import ProviderConfigurationPayload
from app.services.provider_service import ProviderService

router = APIRouter(prefix="/providers", tags=["providers"])


@router.get("")
def list_providers(db: Session = Depends(get_db)):
    service = ProviderService(db)
    return {
        "configurations": service.list_configurations(),
        "health": service.provider_health(),
    }


@router.post("")
def upsert_provider(payload: ProviderConfigurationPayload, db: Session = Depends(get_db)):
    service = ProviderService(db)
    return service.upsert_configuration(payload)
