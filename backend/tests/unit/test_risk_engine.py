from app.risk.engine import RiskEngine


engine = RiskEngine()


def test_risk_sizing_modes() -> None:
    assert round(engine.size_position("percent_of_equity", equity=10000, percentage=0.1, price=50), 4) == 20.0
    assert round(engine.size_position("fixed_cash", equity=0, cash=500, price=25), 4) == 20.0
    assert round(engine.size_position("fixed_quantity", equity=0, quantity=7, price=25), 4) == 7.0
    assert round(engine.size_position("volatility_based", equity=10000, volatility=0.02, risk_fraction=0.01, price=50), 4) == 100.0


def test_risk_limits_and_cooldown() -> None:
    decision = engine.evaluate(
        quantity=10,
        max_quantity=20,
        asset_exposure=0.1,
        max_asset_exposure=0.2,
        market_exposure=0.3,
        max_market_exposure=0.4,
        open_positions=1,
        max_open_positions=3,
        day_pnl=-50,
        max_daily_loss=100,
        drawdown_pct=5,
        max_drawdown_pct=10,
        last_trade_index=1,
        current_index=5,
        cooldown_period=2,
    )
    assert decision.allowed is True
    assert decision.reasons == []

    blocked = engine.evaluate(
        quantity=30,
        max_quantity=20,
        asset_exposure=0.5,
        max_asset_exposure=0.2,
        market_exposure=0.6,
        max_market_exposure=0.4,
        open_positions=4,
        max_open_positions=3,
        day_pnl=-150,
        max_daily_loss=100,
        drawdown_pct=15,
        max_drawdown_pct=10,
        last_trade_index=4,
        current_index=5,
        cooldown_period=3,
    )
    assert blocked.allowed is False
    assert set(blocked.reasons) == {
        "max_position_size",
        "max_asset_exposure",
        "max_market_exposure",
        "max_open_positions",
        "max_daily_loss",
        "max_drawdown",
        "trade_cooldown",
    }


def test_exit_rules() -> None:
    result = engine.should_exit(
        entry_price=100,
        current_price=95,
        stop_loss_pct=4,
        take_profit_pct=10,
        trailing_stop_pct=5,
        highest_price=110,
    )
    assert result["stop_hit"] is True
    assert result["take_profit_hit"] is False
    assert round(result["trailing_price"], 4) == 104.5
    assert result["trailing_hit"] is True
