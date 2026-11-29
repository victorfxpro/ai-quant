from __future__ import annotations

from datetime import datetime, timezone

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.backtesting.data_loader import BacktestDataLoader
from app.backtesting.metrics import calculate_metrics
from app.backtesting.pipeline import BacktestPipeline
from app.backtesting.reports import build_reports
from app.backtesting.simulator import BacktestSimulator
from app.backtesting.state import BacktestState
from app.models.backtest_orders import BacktestOrder
from app.models.backtest_signals import BacktestSignal
from app.models.backtest_trades import BacktestTrade
from app.models.backtests import BacktestRun
from app.schemas.backtest import BacktestRequest
from app.schemas.strategy import StrategyDefinition


def _symbol_of(request: BacktestRequest, strategy_symbols: list[str]) -> str:
    if request.symbol:
        return request.symbol
    return strategy_symbols[0] if strategy_symbols else "UNKNOWN"


class BacktestService:
    def __init__(self, db: Session):
        self.db = db
        self.loader = BacktestDataLoader(db)
        self.pipeline = BacktestPipeline()
        self.simulator = BacktestSimulator()

    def run(self, request: BacktestRequest) -> dict:
        version = self.loader.load_strategy_version(request)
        strategy = StrategyDefinition.model_validate(version.strategy_json)
        candles = self.loader.load_market_data(request)
        pipeline_result = self.pipeline.compute(strategy, candles)
        simulation = self.simulator.run(request, strategy.model_dump(), candles, pipeline_result["signals"])
        reports = build_reports(BacktestState(simulation), request.benchmark_symbol)
        simulation.update(reports)

        state = BacktestState(simulation)
        summary_metrics = calculate_metrics(state)
        summary_metrics["final_equity"] = simulation["equity_curve"][-1] if simulation["equity_curve"] else request.initial_capital
        summary_metrics["orders"] = len(simulation["orders"])
        summary_metrics["trades"] = len(simulation["trades"])
        summary_metrics["equity_curve"] = simulation["equity_curve"]
        summary_metrics["drawdown_curve"] = simulation["drawdown_curve"]
        summary_metrics["monthly_returns"] = simulation["monthly_returns"]
        summary_metrics["benchmark_comparison"] = simulation["benchmark_comparison"]

        record = BacktestRun(
            strategy_version_id=version.id,
            provider_name=request.provider_name,
            market_scope=request.market_scope,
            initial_capital=request.initial_capital,
            benchmark_symbol=request.benchmark_symbol,
            status="completed",
            summary_metrics=summary_metrics,
            assumptions={"mode": request.mode, "allow_short": request.allow_short},
            warnings=[],
            completed_at=datetime.now(timezone.utc),
        )
        self.db.add(record)
        self.db.commit()
        self.db.refresh(record)

        symbol_ref = _symbol_of(request, strategy.market_universe.symbols)

        for order in simulation["orders"]:
            self.db.add(
                BacktestOrder(
                    backtest_id=record.id,
                    symbol_ref=symbol_ref,
                    order_type=str(order.get("type", "market")),
                    side=str(order.get("side", "buy")),
                    quantity=float(order.get("quantity", 0.0) or 0.0),
                    requested_price=order.get("price"),
                    filled_price=order.get("price"),
                    status=str(order.get("status", "filled")),
                    submitted_at=record.created_at,
                    filled_at=record.created_at,
                    reason=order.get("reason"),
                )
            )

        for trade in simulation["trades"]:
            entry_price = float(trade.get("entry_price", 0.0) or 0.0)
            exit_price = float(trade.get("exit_price", 0.0) or 0.0)
            quantity = float(trade.get("quantity", 0.0) or 0.0)
            gross_pnl = (exit_price - entry_price) * quantity
            self.db.add(
                BacktestTrade(
                    backtest_id=record.id,
                    symbol_ref=symbol_ref,
                    entry_time=record.created_at,
                    exit_time=record.completed_at,
                    entry_price=entry_price,
                    exit_price=exit_price,
                    quantity=quantity,
                    fees=float(trade.get("fees", 0.0) or 0.0),
                    slippage=float(trade.get("slippage", 0.0) or 0.0),
                    gross_pnl=gross_pnl,
                    net_pnl=gross_pnl,
                    return_pct=((exit_price - entry_price) / entry_price * 100) if entry_price else 0.0,
                    holding_period=None,
                )
            )

        for signal in simulation["signals"]:
            if signal.get("entry"):
                signal_type = "entry"
            elif signal.get("exit"):
                signal_type = "exit"
            else:
                continue
            self.db.add(
                BacktestSignal(
                    backtest_id=record.id,
                    symbol_ref=symbol_ref,
                    timestamp=record.created_at,
                    signal_type=signal_type,
                    rule_path=None,
                    indicator_snapshot=None,
                    decision_summary=f"evaluated_candles={signal.get('evaluated_candles')}",
                )
            )

        self.db.commit()

        return {
            "backtest_id": record.id,
            "status": record.status,
            "summary_metrics": record.summary_metrics,
            "orders": simulation["orders"],
            "trades": simulation["trades"],
            "signals": simulation["signals"],
            "equity_curve": simulation["equity_curve"],
            "drawdown_curve": simulation["drawdown_curve"],
            "monthly_returns": simulation["monthly_returns"],
            "benchmark_comparison": simulation["benchmark_comparison"],
        }

    def list_runs(self) -> list[BacktestRun]:
        return list(self.db.scalars(select(BacktestRun).order_by(BacktestRun.created_at.desc())))

    def get_run(self, backtest_id: int) -> BacktestRun:
        run = self.db.get(BacktestRun, backtest_id)
        if run is None:
            raise ValueError(f"Backtest {backtest_id} was not found")
        return run

    def list_orders(self, backtest_id: int) -> list[BacktestOrder]:
        return list(
            self.db.scalars(
                select(BacktestOrder)
                .where(BacktestOrder.backtest_id == backtest_id)
                .order_by(BacktestOrder.id.asc())
            )
        )

    def list_trades(self, backtest_id: int) -> list[BacktestTrade]:
        return list(
            self.db.scalars(
                select(BacktestTrade)
                .where(BacktestTrade.backtest_id == backtest_id)
                .order_by(BacktestTrade.id.asc())
            )
        )

    def list_signals(self, backtest_id: int) -> list[BacktestSignal]:
        return list(
            self.db.scalars(
                select(BacktestSignal)
                .where(BacktestSignal.backtest_id == backtest_id)
                .order_by(BacktestSignal.id.asc())
            )
        )
