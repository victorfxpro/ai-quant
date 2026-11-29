from __future__ import annotations

from collections.abc import Sequence


def _as_list(value):
    return value if isinstance(value, list) else [value]


class ConditionEvaluator:
    def evaluate(self, operator: str, left, right) -> bool:
        if operator == "gt":
            return left > right
        if operator == "lt":
            return left < right
        if operator == "gte":
            return left >= right
        if operator == "lte":
            return left <= right
        if operator == "eq":
            return left == right
        if operator == "neq":
            return left != right
        if operator == "between":
            bounds = _as_list(right)
            return len(bounds) == 2 and bounds[0] <= left <= bounds[1]
        if operator == "outside_range":
            bounds = _as_list(right)
            return len(bounds) == 2 and (left < bounds[0] or left > bounds[1])
        if operator == "rising":
            values = _as_list(left)
            return len(values) >= 2 and values[-1] > values[-2]
        if operator == "falling":
            values = _as_list(left)
            return len(values) >= 2 and values[-1] < values[-2]
        if operator == "pct_change_above":
            return left > right
        if operator == "pct_change_below":
            return left < right
        raise ValueError(f"Unsupported comparison operator: {operator}")
