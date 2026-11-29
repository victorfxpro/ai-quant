from __future__ import annotations

from collections.abc import Sequence

from app.engine.indicators.core import _window


def percent_change(values: Sequence[float], length: int) -> float:
    window = _window(values, length + 1)
    baseline = window[0]
    if baseline == 0:
        raise ValueError("cannot compute percent change from zero baseline")
    return ((window[-1] - baseline) / baseline) * 100
