from __future__ import annotations

from fastapi.testclient import TestClient

from app.config import settings
from app.database import Base, engine
from app.main import app

client = TestClient(app)


def setup_function() -> None:
    engine.dispose()
    if settings.sqlite_file.exists():
        settings.sqlite_file.unlink()
    Base.metadata.create_all(bind=engine)


def test_portfolio_route_returns_current_state() -> None:
    account = client.post("/paper-accounts", json={"name": "Main Paper", "starting_cash": 5000, "base_currency": "USD"})
    assert account.status_code == 200

    response = client.get("/portfolio")
    assert response.status_code == 200
    body = response.json()
    assert body["accounts"] == 1
    assert body["total_cash"] == 5000
