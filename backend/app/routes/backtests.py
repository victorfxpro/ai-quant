from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.backtest import BacktestRequest
from app.services.backtest_service import BacktestService

router = APIRouter(prefix="/backtests", tags=["backtests"])


@router.post("/run")
def run_backtest(payload: BacktestRequest, db: Session = Depends(get_db)):
    service = BacktestService(db)
    try:
        return service.run(payload)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.get("")
def list_backtests(db: Session = Depends(get_db)):
    service = BacktestService(db)
    return [
        {
            "id": run.id,
            "status": run.status,
            "provider_name": run.provider_name,
            "summary_metrics": run.summary_metrics,
        }
        for run in service.list_runs()
    ]


@router.get("/{backtest_id}")
def get_backtest(backtest_id: int, db: Session = Depends(get_db)):
    service = BacktestService(db)
    try:
        run = service.get_run(backtest_id)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    return {
        "id": run.id,
        "status": run.status,
        "provider_name": run.provider_name,
        "summary_metrics": run.summary_metrics,
        "assumptions": run.assumptions,
        "warnings": run.warnings,
        "reports": {
            "equity_curve": run.summary_metrics.get("equity_curve", []),
            "drawdown_curve": run.summary_metrics.get("drawdown_curve", []),
            "monthly_returns": run.summary_metrics.get("monthly_returns", {}),
            "benchmark_comparison": run.summary_metrics.get("benchmark_comparison", {}),
        },
            "orders": [
                {
                    "id": order.id,
                    "symbol_ref": order.symbol_ref,
                    "order_type": order.order_type,
                    "side": order.side,
                    "quantity": order.quantity,
                    "requested_price": order.requested_price,
                    "filled_price": order.filled_price,
                    "status": order.status,
                    "reason": order.reason,
                }
                for order in service.list_orders(backtest_id)
            ],
            "trades": [
                {
                    "id": trade.id,
                    "symbol_ref": trade.symbol_ref,
                    "entry_price": trade.entry_price,
                    "exit_price": trade.exit_price,
                    "quantity": trade.quantity,
                    "fees": trade.fees,
                    "slippage": trade.slippage,
                    "gross_pnl": trade.gross_pnl,
                    "net_pnl": trade.net_pnl,
                    "return_pct": trade.return_pct,
                    "holding_period": trade.holding_period,
                }
                for trade in service.list_trades(backtest_id)
            ],
            "signals": [
                {
                    "id": signal.id,
                    "symbol_ref": signal.symbol_ref,
                    "signal_type": signal.signal_type,
                    "rule_path": signal.rule_path,
                    "decision_summary": signal.decision_summary,
                }
                for signal in service.list_signals(backtest_id)
            ],
        }
