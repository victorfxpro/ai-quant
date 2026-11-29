from __future__ import annotations

from collections.abc import Sequence

from app.engine.indicators.core import _window


def rsi(values: Sequence[float], length: int) -> float:
    window = _window(values, length + 1)
    gains = []
    losses = []
    for previous, current in zip(window, window[1:], strict=False):
        delta = current - previous
        gains.append(max(delta, 0))
        losses.append(abs(min(delta, 0)))
    avg_gain = sum(gains) / length
    avg_loss = sum(losses) / length
    if avg_loss == 0:
        return 100.0
    rs = avg_gain / avg_loss
    return 100 - (100 / (1 + rs))


def macd(values: Sequence[float], fast_length: int = 12, slow_length: int = 26) -> float:
    from app.engine.indicators.core import ema

    return ema(values, fast_length) - ema(values, slow_length)


def roc(values: Sequence[float], length: int) -> float:
    window = _window(values, length + 1)
    start = window[0]
    if start == 0:
        raise ValueError("cannot compute rate of change from zero baseline")
    return ((window[-1] - start) / start) * 100


def momentum(values: Sequence[float], length: int) -> float:
    window = _window(values, length + 1)
    return window[-1] - window[0]
