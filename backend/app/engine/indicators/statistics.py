from __future__ import annotations

from collections.abc import Sequence
from math import sqrt

from app.engine.indicators.core import _window


def rolling_high(values: Sequence[float], length: int) -> float:
    return max(_window(values, length))


def rolling_low(values: Sequence[float], length: int) -> float:
    return min(_window(values, length))


def z_score(values: Sequence[float], length: int) -> float:
    window = _window(values, length)
    mean = sum(window) / length
    variance = sum((value - mean) ** 2 for value in window) / length
    std_dev = sqrt(variance)
    if std_dev == 0:
        return 0.0
    return (window[-1] - mean) / std_dev
