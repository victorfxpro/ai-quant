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


def create_strategy_version() -> int:
    payload = load_fixture("valid_strategy.json")
    response = client.post("/strategies", json=payload)
    assert response.status_code == 200
    return response.json()["current_version_id"]


def create_account() -> int:
    response = client.post("/paper-accounts", json={"name": "Main Paper", "starting_cash": 10000})
    assert response.status_code == 200
    return response.json()["id"]


def test_paper_trading_lifecycle() -> None:
    strategy_version_id = create_strategy_version()
    account_id = create_account()

    created_bot = client.post(
        "/paper-bots",
        json={
            "paper_account_id": account_id,
            "strategy_version_id": strategy_version_id,
            "provider_name": "mock",
        },
    )
    assert created_bot.status_code == 200
    bot_id = created_bot.json()["id"]

    assert client.post(f"/paper-bots/{bot_id}/start").status_code == 200
    assert client.post(f"/paper-bots/{bot_id}/pause").status_code == 200
    assert client.post(f"/paper-bots/{bot_id}/resume").status_code == 200
    assert client.post(f"/paper-bots/{bot_id}/stop").status_code == 200

    listed = client.get("/paper-bots")
    assert listed.status_code == 200
    assert listed.json()
