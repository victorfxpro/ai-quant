from app.engine.indicators.price import percent_change
from app.engine.indicators.volatility import adx, atr, bollinger_bands, rolling_volatility, stochastic, supertrend
from app.engine.indicators.volume import obv, vwap


HIGHS = [11.0, 12.0, 13.0, 14.0, 15.0]
LOWS = [9.0, 10.0, 11.0, 12.0, 13.0]
CLOSES = [10.0, 11.0, 12.0, 13.0, 14.0]
VOLUMES = [100.0, 110.0, 120.0, 130.0, 140.0]


def test_volatility_indicators() -> None:
    bands = bollinger_bands(CLOSES, 5)
    assert round(bands["middle"], 4) == 12.0
    assert round(atr(HIGHS, LOWS, CLOSES, 4), 4) == 2.0
    assert round(adx(HIGHS, LOWS, CLOSES, 4), 4) == 2.0
    assert round(stochastic(HIGHS, LOWS, CLOSES, 5), 4) == 83.3333
    assert round(rolling_volatility(CLOSES, 5), 4) == 1.4142
    assert round(supertrend(HIGHS, LOWS, CLOSES, 4), 4) == 8.0


def test_volume_and_price_indicators() -> None:
    assert round(vwap(HIGHS, LOWS, CLOSES, VOLUMES, 5), 4) == 12.1667
    assert obv(CLOSES, VOLUMES) == 140.0
    assert round(percent_change(CLOSES, 4), 4) == 40.0
