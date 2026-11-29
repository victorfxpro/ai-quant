from __future__ import annotations

import json
from pathlib import Path

from app.services.strategy_validator import StrategyValidator


FIXTURES = Path(__file__).resolve().parent.parent / "fixtures" / "strategies"


def load_fixture(name: str) -> dict:
    return json.loads((FIXTURES / name).read_text(encoding="utf-8"))


def test_valid_strategy_schema_passes() -> None:
    validator = StrategyValidator()

    result = validator.validate(load_fixture("valid_strategy.json"))

    assert result["valid"] is True
    assert result["errors"] == []


def test_invalid_strategy_schema_fails() -> None:
    validator = StrategyValidator()

    result = validator.validate(load_fixture("invalid_strategy.json"))

    assert result["valid"] is False
    assert result["errors"]


def test_nested_rule_group_is_supported() -> None:
    validator = StrategyValidator()
    payload = load_fixture("valid_strategy.json")
    payload["entry_rule_groups"][0]["groups"] = [
        {
            "logic": "OR",
            "conditions": [
                {
                    "left": {"kind": "price", "field": "close"},
                    "operator": "gte",
                    "right": {"kind": "number", "value": 100}
                }
            ],
            "groups": []
        }
    ]

    result = validator.validate(payload)

    assert result["valid"] is True
