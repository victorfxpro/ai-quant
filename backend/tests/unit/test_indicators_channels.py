from app.engine.indicators.channels import donchian_channels, keltner_channels
from app.engine.indicators.statistics import rolling_high, rolling_low, z_score


HIGHS = [11.0, 12.0, 13.0, 14.0, 15.0]
LOWS = [9.0, 10.0, 11.0, 12.0, 13.0]
CLOSES = [10.0, 11.0, 12.0, 13.0, 14.0]


def test_channel_indicators() -> None:
    donchian = donchian_channels(HIGHS, LOWS, 5)
    assert donchian["upper"] == 15.0
    assert donchian["lower"] == 9.0

    keltner = keltner_channels(HIGHS, LOWS, CLOSES, 4)
    assert round(keltner["middle"], 4) == 12.824
    assert round(keltner["upper"], 4) == 16.824
    assert round(keltner["lower"], 4) == 8.824


def test_statistical_indicators() -> None:
    assert rolling_high(CLOSES, 5) == 14.0
    assert rolling_low(CLOSES, 5) == 10.0
    assert round(z_score(CLOSES, 5), 4) == 1.4142
