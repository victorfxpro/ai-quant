from __future__ import annotations

from collections.abc import Sequence

from app.engine.indicators.core import _window, ema
from app.engine.indicators.volatility import atr


def donchian_channels(highs: Sequence[float], lows: Sequence[float], length: int) -> dict[str, float]:
    high_window = _window(highs, length)
    low_window = _window(lows, length)
    return {"upper": max(high_window), "lower": min(low_window)}


def keltner_channels(highs: Sequence[float], lows: Sequence[float], closes: Sequence[float], length: int, multiplier: float = 2.0) -> dict[str, float]:
    basis = ema(closes, length)
    range_value = atr(highs, lows, closes, length)
    return {"middle": basis, "upper": basis + multiplier * range_value, "lower": basis - multiplier * range_value}
