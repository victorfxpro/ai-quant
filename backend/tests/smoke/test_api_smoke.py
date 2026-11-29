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


def _create_strategy_version() -> int:
    payload = load_fixture("valid_strategy.json")
    response = client.post("/strategies", json=payload)
    assert response.status_code == 200
    return response.json()["current_version_id"]


def test_major_api_surfaces_smoke() -> None:
    strategy_version_id = _create_strategy_version()

    assert client.get("/health").status_code == 200
    assert client.get("/providers").status_code == 200
    assert client.get("/markets/search", params={"query": "mock"}).status_code == 200
    assert client.get("/market-data/preview", params={"symbol": "MOCK-USD", "timeframe": "1d"}).status_code == 200
    assert client.post("/strategies/validate", json=load_fixture("valid_strategy.json")).status_code == 200
    assert client.post(
        "/backtests/run",
        json={
            "strategy_version_id": strategy_version_id,
            "provider_name": "mock",
            "symbol": "MOCK-USD",
            "timeframe": "1d",
            "initial_capital": 10000,
        },
    ).status_code == 200
    assert client.post(
        "/optimization/run",
        json={
            "strategy_version_id": strategy_version_id,
            "search_type": "grid",
            "ranking_metric": "total_return",
            "parameter_ranges": [
                {"path": "indicators[0].params.length", "kind": "int", "values": [10, 20]}
            ],
        },
    ).status_code == 200
    assert client.post(
        "/walk-forward/run",
        json={
            "strategy_version_id": strategy_version_id,
            "ranking_metric": "total_return",
            "train_window": 20,
            "test_window": 10,
            "step": 10,
        },
    ).status_code == 200
    assert client.post(
        "/ai/generate-strategy",
        json={"prompt": "trend strategy", "template": load_fixture("valid_strategy.json")},
    ).status_code == 200
    account = client.post("/paper-accounts", json={"name": "Main Paper", "starting_cash": 10000}).json()
    bot = client.post(
        "/paper-bots",
        json={
            "paper_account_id": account["id"],
            "strategy_version_id": strategy_version_id,
            "provider_name": "mock",
        },
    ).json()
    assert client.post(f"/paper-bots/{bot['id']}/start").status_code == 200
    assert client.get("/portfolio").status_code == 200
