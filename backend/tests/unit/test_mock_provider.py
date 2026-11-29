from app.providers.mock_provider import MockProvider


def test_mock_provider_returns_repeatable_search_results() -> None:
    provider = MockProvider()

    result = provider.search_symbols("mock", "crypto")

    assert len(result) == 1
    assert result[0]["provider"] == "mock"
    assert result[0]["market_type"] == "crypto"


def test_mock_provider_returns_repeatable_ohlcv() -> None:
    provider = MockProvider()

    candles = provider.get_ohlcv("MOCK-USD", "1d", limit=2)

    assert len(candles) == 2
    assert candles[0]["open"] == 100.0
    assert candles[1]["close"] == 101.5
