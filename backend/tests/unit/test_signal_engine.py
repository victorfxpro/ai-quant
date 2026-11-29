from __future__ import annotations

from app.engine.condition_evaluator import ConditionEvaluator
from app.engine.expression_resolver import ExpressionResolver
from app.engine.rule_group_evaluator import RuleGroupEvaluator
from app.engine.signal_engine import SignalEngine
from app.schemas.strategy import IndicatorRef, NumberRef, PriceRef, StrategyDefinition


CANDLES = [
    {"timestamp": 1, "open": 10, "high": 11, "low": 9, "close": 10, "adjusted_close": 10, "volume": 100},
    {"timestamp": 2, "open": 10, "high": 12, "low": 10, "close": 11, "adjusted_close": 11, "volume": 110},
    {"timestamp": 3, "open": 11, "high": 13, "low": 10, "close": 12, "adjusted_close": 12, "volume": 120},
    {"timestamp": 4, "open": 12, "high": 14, "low": 11, "close": 13, "adjusted_close": 13, "volume": 130},
    {"timestamp": 5, "open": 13, "high": 15, "low": 12, "close": 14, "adjusted_close": 14, "volume": 140},
]


def build_strategy() -> StrategyDefinition:
    return StrategyDefinition.model_validate(
        {
            "schema_version": "1.0.0",
            "name": "Signal Test",
            "description": "Strategy for signal tests",
            "market_universe": {
                "market_type": "stock",
                "symbols": ["AAPL"],
                "provider": "yfinance",
                "timeframe": "1d",
            },
            "entry_rule_groups": [
                {
                    "logic": "AND",
                    "conditions": [
                        {
                            "left": {"kind": "price", "field": "close"},
                            "operator": "gt",
                            "right": {"kind": "number", "value": 11},
                        }
                    ],
                    "groups": [],
                }
            ],
            "exit_rule_groups": [
                {
                    "logic": "AND",
                    "conditions": [
                        {
                            "left": {"kind": "price", "field": "close"},
                            "operator": "lt",
                            "right": {"kind": "number", "value": 11},
                        }
                    ],
                    "groups": [],
                }
            ],
            "indicators": [],
            "risk_config": {"settings": {}},
            "portfolio_config": {"max_positions": 1, "rebalance": False, "allocation_mode": "equal_weight"},
            "execution_config": {"mode": "backtest", "allow_short": False, "fees_bps": 0, "slippage_bps": 0},
            "metadata": {},
        }
    )


def test_expression_resolver_maps_price_and_indicator_values() -> None:
    resolver = ExpressionResolver(CANDLES)
    close_value = resolver.resolve(build_strategy().entry_rule_groups[0].conditions[0].left)
    indicator_value = resolver.resolve(IndicatorRef(name="sma", params={"length": 3}))

    assert close_value == 14
    assert round(indicator_value, 4) == 13.0


def test_condition_evaluator_handles_core_comparisons() -> None:
    evaluator = ConditionEvaluator()

    assert evaluator.evaluate("gt", 5, 4) is True
    assert evaluator.evaluate("between", 5, [4, 6]) is True
    assert evaluator.evaluate("outside_range", 7, [1, 6]) is True
    assert evaluator.evaluate("pct_change_above", 2.5, 2.0) is True


def test_rule_group_and_signal_engine_use_no_lookahead() -> None:
    strategy = build_strategy()
    engine = SignalEngine()
    signals = engine.generate(strategy, CANDLES)

    assert len(signals) == 3
    assert signals[0]["evaluated_candles"] == 3
    assert signals[-1]["entry"] is True
    assert signals[-1]["timestamp"] == 5


def test_cross_logic_is_supported() -> None:
    strategy = build_strategy()
    resolver = ExpressionResolver(CANDLES)
    evaluator = RuleGroupEvaluator(resolver)
    condition = strategy.entry_rule_groups[0].conditions[0].model_copy(
        update={
            "left": PriceRef(field="close"),
            "operator": "crosses_above",
            "right": NumberRef(value=12),
        }
    )

    assert evaluator.evaluate_condition(condition) is False
