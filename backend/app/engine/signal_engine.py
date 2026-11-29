from __future__ import annotations

from collections.abc import Sequence
from typing import Any

from app.engine.expression_resolver import ExpressionResolver
from app.engine.rule_group_evaluator import RuleGroupEvaluator
from app.schemas.strategy import StrategyDefinition


class SignalEngine:
    def generate(self, strategy: StrategyDefinition, candles: Sequence[dict[str, Any]]) -> list[dict[str, Any]]:
        signals: list[dict[str, Any]] = []
        min_history = 3
        for index in range(min_history, len(candles) + 1):
            window = candles[:index]
            resolver = ExpressionResolver(window)
            evaluator = RuleGroupEvaluator(resolver)
            try:
                entry = all(evaluator.evaluate_group(group) for group in strategy.entry_rule_groups)
                exit_signal = all(evaluator.evaluate_group(group) for group in strategy.exit_rule_groups)
            except ValueError as exc:
                if "not enough values" in str(exc):
                    continue
                raise
            signals.append(
                {
                    "timestamp": window[-1].get("timestamp", index - 1),
                    "entry": entry,
                    "exit": exit_signal,
                    "evaluated_candles": index,
                }
            )
        return signals
