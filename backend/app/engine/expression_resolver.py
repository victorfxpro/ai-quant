from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Any

from app.engine.indicators.channels import donchian_channels, keltner_channels
from app.engine.indicators.core import adjusted_close_series, close_series, ema, high_series, low_series, open_series, sma, volume_series, wma
from app.engine.indicators.momentum import macd, momentum, roc, rsi
from app.engine.indicators.price import percent_change
from app.engine.indicators.statistics import rolling_high, rolling_low, z_score
from app.engine.indicators.volatility import adx, atr, bollinger_bands, rolling_volatility, stochastic, supertrend
from app.engine.indicators.volume import obv, vwap
from app.schemas.strategy import IndicatorRef, NumberRef, PriceRef


class ExpressionResolver:
    def __init__(self, candles: Sequence[Mapping[str, Any]]):
        self.candles = candles

    def resolve(self, operand: IndicatorRef | NumberRef | PriceRef) -> Any:
        if isinstance(operand, NumberRef):
            return operand.value
        if isinstance(operand, PriceRef):
            return self._series_for_field(operand.field)[-1]
        return self._resolve_indicator(operand)

    def _series_for_field(self, field: str) -> list[float]:
        mapping = {
            "open": open_series,
            "high": high_series,
            "low": low_series,
            "close": close_series,
            "adjusted_close": adjusted_close_series,
            "volume": volume_series,
        }
        values: list[float] = []
        for candle in self.candles:
            if field == "adjusted_close" and field not in candle:
                values.append(float(candle["close"]))
            else:
                values.append(float(candle[field]))
        return mapping[field](values)

    def _resolve_indicator(self, indicator: IndicatorRef) -> Any:
        name = indicator.name
        params = indicator.params
        closes = self._series_for_field("close")
        highs = self._series_for_field("high")
        lows = self._series_for_field("low")
        volumes = self._series_for_field("volume")
        adjusted = self._series_for_field("adjusted_close")

        if name == "open":
            return self._series_for_field("open")[-1]
        if name == "high":
            return highs[-1]
        if name == "low":
            return lows[-1]
        if name == "close":
            return closes[-1]
        if name == "adjusted_close":
            return adjusted[-1]
        if name == "volume":
            return volumes[-1]
        if name == "sma":
            return sma(closes, int(params.get("length", min(14, len(closes)))))
        if name == "ema":
            return ema(closes, int(params.get("length", min(14, len(closes)))))
        if name == "wma":
            return wma(closes, int(params.get("length", min(14, len(closes)))))
        if name == "rsi":
            return rsi(closes, int(params.get("length", min(14, max(1, len(closes) - 1)))))
        if name == "macd":
            fast_length = int(params.get("fast_length", 12))
            slow_length = int(params.get("slow_length", 26))
            if len(closes) < slow_length:
                fast_length = min(fast_length, len(closes))
                slow_length = min(slow_length, len(closes))
            return macd(closes, fast_length, slow_length)
        if name == "bollinger_bands":
            return bollinger_bands(closes, int(params.get("length", min(20, len(closes)))), float(params.get("std_dev", 2.0)))
        if name == "atr":
            return atr(highs, lows, closes, int(params.get("length", min(14, max(1, len(closes) - 1)))))
        if name == "adx":
            return adx(highs, lows, closes, int(params.get("length", min(14, max(1, len(closes) - 1)))))
        if name == "stochastic":
            return stochastic(highs, lows, closes, int(params.get("length", min(14, len(closes)))))
        if name == "vwap":
            return vwap(highs, lows, closes, volumes, int(params.get("length", min(14, len(closes)))))
        if name == "obv":
            return obv(closes, volumes)
        if name == "roc":
            return roc(closes, int(params.get("length", min(14, max(1, len(closes) - 1)))))
        if name == "momentum":
            return momentum(closes, int(params.get("length", min(14, max(1, len(closes) - 1)))))
        if name == "donchian_channels":
            return donchian_channels(highs, lows, int(params.get("length", min(20, len(closes)))))
        if name == "keltner_channels":
            return keltner_channels(highs, lows, closes, int(params.get("length", min(20, len(closes)))), float(params.get("multiplier", 2.0)))
        if name == "supertrend":
            return supertrend(highs, lows, closes, int(params.get("length", min(14, max(1, len(closes) - 1)))) , float(params.get("multiplier", 3.0)))
        if name == "rolling_volatility":
            return rolling_volatility(closes, int(params.get("length", min(20, len(closes)))))
        if name == "rolling_high":
            return rolling_high(highs, int(params.get("length", min(20, len(closes)))))
        if name == "rolling_low":
            return rolling_low(lows, int(params.get("length", min(20, len(closes)))))
        if name == "percent_change":
            return percent_change(closes, int(params.get("length", max(1, min(1, len(closes) - 1)))))
        if name == "z_score":
            return z_score(closes, int(params.get("length", min(20, len(closes)))))
        raise ValueError(f"Unsupported indicator: {name}")
