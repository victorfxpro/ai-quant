from __future__ import annotations

import json
from pathlib import Path

from fastapi.testclient import TestClient

from app.config import settings
from app.database import Base, engine
from app.main import app

client = TestClient(app)
FIXTURES = Path(__file__).resolve().parent.parent / "fixtures" / "strategies"


def load_fixture(name: str) -> dict:
    return json.loads((FIXTURES / name).read_text(encoding="utf-8"))


def setup_function() -> None:
    engine.dispose()
    if settings.sqlite_file.exists():
        settings.sqlite_file.unlink()
    Base.metadata.create_all(bind=engine)


def test_strategy_crud_duplicate_export_import_and_validate() -> None:
    payload = load_fixture("valid_strategy.json")

    created = client.post("/strategies", json=payload)
    assert created.status_code == 200
    created_body = created.json()
    strategy_id = created_body["id"]

    listed = client.get("/strategies")
    assert listed.status_code == 200
    assert len(listed.json()) == 1

    fetched = client.get(f"/strategies/{strategy_id}")
    assert fetched.status_code == 200
    assert fetched.json()["name"] == payload["name"]

    updated_payload = dict(payload)
    updated_payload["name"] = "Updated Strategy"
    updated = client.put(f"/strategies/{strategy_id}", json=updated_payload)
    assert updated.status_code == 200
    assert updated.json()["name"] == "Updated Strategy"

    duplicated = client.post(f"/strategies/{strategy_id}/duplicate")
    assert duplicated.status_code == 200
    assert duplicated.json()["name"].endswith("Copy")

    exported = client.get(f"/strategies/{strategy_id}/export")
    assert exported.status_code == 200
    assert exported.json()["strategy"]["name"] == "Updated Strategy"

    imported = client.post("/strategies/import", json=exported.json())
    assert imported.status_code == 200
    assert imported.json()["name"] == "Updated Strategy"

    validated = client.post("/strategies/validate", json=payload)
    assert validated.status_code == 200
    assert validated.json()["valid"] is True

    deleted = client.delete(f"/strategies/{strategy_id}")
    assert deleted.status_code == 204


def test_invalid_strategy_is_rejected() -> None:
    invalid_payload = load_fixture("invalid_strategy.json")

    response = client.post("/strategies", json=invalid_payload)

    assert response.status_code == 400
    assert response.json()["detail"]
