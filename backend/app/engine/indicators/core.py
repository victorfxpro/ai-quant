from __future__ import annotations

from collections.abc import Sequence


def _window(values: Sequence[float], length: int) -> Sequence[float]:
    if length <= 0:
        raise ValueError("length must be positive")
    if len(values) < length:
        raise ValueError("not enough values for requested window")
    return values[-length:]


def open_series(values: Sequence[float]) -> list[float]:
    return list(values)


def high_series(values: Sequence[float]) -> list[float]:
    return list(values)


def low_series(values: Sequence[float]) -> list[float]:
    return list(values)


def close_series(values: Sequence[float]) -> list[float]:
    return list(values)


def adjusted_close_series(values: Sequence[float]) -> list[float]:
    return list(values)


def volume_series(values: Sequence[float]) -> list[float]:
    return list(values)


def sma(values: Sequence[float], length: int) -> float:
    window = _window(values, length)
    return sum(window) / length


def ema(values: Sequence[float], length: int) -> float:
    window = _window(values, length)
    multiplier = 2 / (length + 1)
    ema_value = window[0]
    for value in window[1:]:
        ema_value = (value - ema_value) * multiplier + ema_value
    return ema_value


def wma(values: Sequence[float], length: int) -> float:
    window = _window(values, length)
    weights = list(range(1, length + 1))
    weighted_sum = sum(value * weight for value, weight in zip(window, weights, strict=False))
    return weighted_sum / sum(weights)
