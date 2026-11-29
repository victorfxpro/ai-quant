from __future__ import annotations

from collections.abc import Sequence

from app.engine.indicators.core import _window


def vwap(highs: Sequence[float], lows: Sequence[float], closes: Sequence[float], volumes: Sequence[float], length: int) -> float:
    high_window = _window(highs, length)
    low_window = _window(lows, length)
    close_window = _window(closes, length)
    volume_window = _window(volumes, length)
    typical_prices = [((h + l + c) / 3) for h, l, c in zip(high_window, low_window, close_window, strict=False)]
    weighted = sum(price * volume for price, volume in zip(typical_prices, volume_window, strict=False))
    total_volume = sum(volume_window)
    if total_volume == 0:
        raise ValueError("cannot compute VWAP with zero total volume")
    return weighted / total_volume


def obv(closes: Sequence[float], volumes: Sequence[float]) -> float:
    close_window = _window(closes, 2)
    volume_window = _window(volumes, 2)
    previous, current = close_window
    volume = volume_window[-1]
    if current > previous:
        return volume
    if current < previous:
        return -volume
    return 0.0
