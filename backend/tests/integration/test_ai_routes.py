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


def test_ai_routes_generate_explain_improve_and_variants() -> None:
    template = load_fixture("valid_strategy.json")

    generated = client.post("/ai/generate-strategy", json={"prompt": "trend strategy", "template": template})
    assert generated.status_code == 200
    assert generated.json()["validation"]["valid"] is True
    assert generated.json()["warnings"]

    explained = client.post("/ai/explain-strategy", json={"strategy": template})
    assert explained.status_code == 200
    assert explained.json()["explanation"]

    improved = client.post("/ai/improve-strategy", json={"strategy": template, "backtest_summary": {"max_drawdown": 12}})
    assert improved.status_code == 200
    assert improved.json()["improvements"]

    variants = client.post("/ai/generate-variants", json={"strategy": template})
    assert variants.status_code == 200
    assert len(variants.json()["variants"]) == 2
    assert variants.json()["validation"][0]["valid"] is True


def test_ai_routes_reject_missing_strategy_payloads() -> None:
    response = client.post("/ai/explain-strategy", json={})
    assert response.status_code == 400
