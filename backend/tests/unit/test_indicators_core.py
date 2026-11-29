from app.engine.indicators.core import adjusted_close_series, close_series, ema, high_series, low_series, open_series, sma, volume_series, wma
from app.engine.indicators.momentum import macd, momentum, roc, rsi


VALUES = [10.0, 11.0, 12.0, 13.0, 14.0]


def test_price_series_passthrough() -> None:
    assert open_series(VALUES) == VALUES
    assert high_series(VALUES) == VALUES
    assert low_series(VALUES) == VALUES
    assert close_series(VALUES) == VALUES
    assert adjusted_close_series(VALUES) == VALUES
    assert volume_series(VALUES) == VALUES


def test_core_moving_averages() -> None:
    assert sma(VALUES, 3) == 13.0
    assert round(ema(VALUES, 3), 4) == 13.25
    assert round(wma(VALUES, 3), 4) == 13.3333


def test_momentum_indicators() -> None:
    assert round(rsi(VALUES, 4), 4) == 100.0
    assert round(macd(list(range(1, 31))), 4) == 6.0504
    assert round(roc(VALUES, 4), 4) == 40.0
    assert momentum(VALUES, 4) == 4.0
