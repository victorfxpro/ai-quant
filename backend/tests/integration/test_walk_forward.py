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


def test_walk_forward_run_list_and_detail() -> None:
    strategy_version_id = create_strategy_version()
    payload = {
        "strategy_version_id": strategy_version_id,
        "ranking_metric": "total_return",
        "train_window": 20,
        "test_window": 10,
        "step": 10,
    }

    created = client.post("/walk-forward/run", json=payload)
    assert created.status_code == 200
    run_id = created.json()["walk_forward_run_id"]
    assert created.json()["segment_results"]
    assert isinstance(created.json()["warnings"], list)

    listed = client.get("/walk-forward")
    assert listed.status_code == 200
    assert len(listed.json()) == 1

    detail = client.get(f"/walk-forward/{run_id}")
    assert detail.status_code == 200
    assert detail.json()["segment_results"]
    assert isinstance(detail.json()["warnings"], list)
