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


def test_grid_and_random_optimization() -> None:
    strategy_version_id = create_strategy_version()
    payload = {
        "strategy_version_id": strategy_version_id,
        "search_type": "grid",
        "ranking_metric": "total_return",
        "parameter_ranges": [
            {"path": "indicators[0].params.length", "kind": "int", "values": [10, 20, 30]}
        ],
    }

    created = client.post("/optimization/run", json=payload)
    assert created.status_code == 200
    run_id = created.json()["optimization_run_id"]
    assert created.json()["results"]

    listed = client.get("/optimization")
    assert listed.status_code == 200
    assert len(listed.json()) == 1

    detail = client.get(f"/optimization/{run_id}")
    assert detail.status_code == 200
    assert detail.json()["results"][0]["rank"] == 1

    random_payload = dict(payload)
    random_payload["search_type"] = "random"
    random_payload["max_random_samples"] = 3
    second = client.post("/optimization/run", json=random_payload)
    assert second.status_code == 200
    assert len(second.json()["results"]) == 3
