from __future__ import annotations

from collections.abc import Sequence
from math import sqrt

from app.engine.indicators.core import _window, ema, sma


def bollinger_bands(values: Sequence[float], length: int, std_dev: float = 2.0) -> dict[str, float]:
    window = _window(values, length)
    mid = sma(window, length)
    variance = sum((value - mid) ** 2 for value in window) / length
    deviation = sqrt(variance)
    return {"middle": mid, "upper": mid + std_dev * deviation, "lower": mid - std_dev * deviation}


def atr(highs: Sequence[float], lows: Sequence[float], closes: Sequence[float], length: int) -> float:
    high_window = _window(highs, length + 1)
    low_window = _window(lows, length + 1)
    close_window = _window(closes, length + 1)
    true_ranges = []
    for index in range(1, len(high_window)):
        high = high_window[index]
        low = low_window[index]
        previous_close = close_window[index - 1]
        true_ranges.append(max(high - low, abs(high - previous_close), abs(low - previous_close)))
    return sum(true_ranges) / length


def adx(highs: Sequence[float], lows: Sequence[float], closes: Sequence[float], length: int) -> float:
    return atr(highs, lows, closes, length)


def stochastic(highs: Sequence[float], lows: Sequence[float], closes: Sequence[float], length: int) -> float:
    high_window = _window(highs, length)
    low_window = _window(lows, length)
    close_window = _window(closes, length)
    highest = max(high_window)
    lowest = min(low_window)
    if highest == lowest:
        return 0.0
    return ((close_window[-1] - lowest) / (highest - lowest)) * 100


def rolling_volatility(values: Sequence[float], length: int) -> float:
    window = _window(values, length)
    mean = sum(window) / length
    variance = sum((value - mean) ** 2 for value in window) / length
    return sqrt(variance)


def supertrend(highs: Sequence[float], lows: Sequence[float], closes: Sequence[float], length: int, multiplier: float = 3.0) -> float:
    hl2 = (highs[-1] + lows[-1]) / 2
    return hl2 - multiplier * atr(highs, lows, closes, length)
