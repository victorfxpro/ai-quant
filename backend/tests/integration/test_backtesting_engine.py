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


def create_strategy() -> int:
    payload = load_fixture("valid_strategy.json")
    response = client.post("/strategies", json=payload)
    assert response.status_code == 200
    return response.json()["current_version_id"]


def test_backtest_run_list_and_detail() -> None:
    strategy_version_id = create_strategy()
    payload = {
        "strategy_version_id": strategy_version_id,
        "provider_name": "mock",
        "symbol": "MOCK-USD",
        "timeframe": "1d",
        "initial_capital": 10000,
        "mode": "single_asset",
        "allow_short": False,
        "fees_bps": 10,
        "slippage_bps": 5,
        "spread_bps": 1,
    }

    created = client.post("/backtests/run", json=payload)
    assert created.status_code == 200
    created_body = created.json()
    assert created_body["status"] == "completed"
    assert created_body["summary_metrics"]["orders"] >= 0
    assert created_body["signals"]
    assert created_body["equity_curve"]

    listed = client.get("/backtests")
    assert listed.status_code == 200
    assert len(listed.json()) == 1

    detail = client.get(f"/backtests/{created_body['backtest_id']}")
    assert detail.status_code == 200
    assert detail.json()["status"] == "completed"


def test_backtest_rejects_missing_strategy_reference() -> None:
    response = client.post(
        "/backtests/run",
        json={
            "provider_name": "mock",
            "symbol": "MOCK-USD",
            "timeframe": "1d",
        },
    )

    assert response.status_code == 400
