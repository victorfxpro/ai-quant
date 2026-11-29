from __future__ import annotations

from collections.abc import Sequence

from app.engine.condition_evaluator import ConditionEvaluator
from app.engine.expression_resolver import ExpressionResolver
from app.schemas.strategy import Condition, RuleGroup


class RuleGroupEvaluator:
    def __init__(self, resolver: ExpressionResolver):
        self.resolver = resolver
        self.condition_evaluator = ConditionEvaluator()

    def evaluate_group(self, group: RuleGroup) -> bool:
        results = [self.evaluate_condition(condition) for condition in group.conditions]
        results.extend(self.evaluate_group(nested) for nested in group.groups)
        if not results:
            return False
        if group.logic == "AND":
            return all(results)
        return any(results)

    def evaluate_condition(self, condition: Condition) -> bool:
        if condition.operator == "crosses_above":
            return self._crosses(condition.left, condition.right, direction="above")
        if condition.operator == "crosses_below":
            return self._crosses(condition.left, condition.right, direction="below")
        left = self.resolver.resolve(condition.left)
        if isinstance(condition.right, list):
            right = [self.resolver.resolve(operand) for operand in condition.right]
        else:
            right = self.resolver.resolve(condition.right)
        return self.condition_evaluator.evaluate(condition.operator, left, right)

    def _crosses(self, left_operand, right_operand, direction: str) -> bool:
        left_series = self._operand_series(left_operand)
        right_series = self._operand_series(right_operand)
        if len(left_series) < 2 or len(right_series) < 2:
            return False
        previous_left, current_left = left_series[-2], left_series[-1]
        previous_right, current_right = right_series[-2], right_series[-1]
        if direction == "above":
            return previous_left <= previous_right and current_left > current_right
        return previous_left >= previous_right and current_left < current_right

    def _operand_series(self, operand) -> Sequence[float]:
        if getattr(operand, "kind", None) == "price":
            return self.resolver._series_for_field(operand.field)
        value = self.resolver.resolve(operand)
        if isinstance(value, dict):
            if "middle" in value:
                return [value["middle"], value["middle"]]
            return [next(iter(value.values())), next(iter(value.values()))]
        if isinstance(value, list):
            return value
        return [value, value]
