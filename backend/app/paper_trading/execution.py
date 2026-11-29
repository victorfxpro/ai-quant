from __future__ import annotations

from datetime import datetime, timezone

from sqlalchemy.orm import Session

from app.models.bot_logs import BotLogEntry
from app.models.paper_accounts import PaperAccount
from app.models.paper_bots import PaperBot
from app.models.paper_orders import PaperOrder
from app.models.paper_positions import PaperPosition
from app.models.paper_trades import PaperTrade
from app.risk.engine import RiskEngine


class PaperExecutionService:
    def __init__(self, db: Session):
        self.db = db
        self.risk = RiskEngine()

    def place_simulated_order(self, account: PaperAccount, bot: PaperBot, symbol_ref: str, price: float, quantity: float) -> PaperOrder:
        decision = self.risk.evaluate(
            quantity=quantity,
            max_quantity=1000,
            asset_exposure=0.1,
            max_asset_exposure=0.5,
            market_exposure=0.1,
            max_market_exposure=1.0,
            open_positions=0,
            max_open_positions=5,
            day_pnl=0,
            max_daily_loss=1000,
            drawdown_pct=0,
            max_drawdown_pct=50,
            last_trade_index=None,
            current_index=1,
            cooldown_period=0,
        )
        if not decision.allowed:
            raise ValueError(decision.reasons)
        order = PaperOrder(
            paper_account_id=account.id,
            paper_bot_id=bot.id,
            symbol_ref=symbol_ref,
            order_type="market",
            side="buy",
            quantity=quantity,
            requested_price=price,
            filled_price=price,
            status="filled",
            submitted_at=datetime.now(timezone.utc),
            filled_at=datetime.now(timezone.utc),
            risk_check_snapshot={"allowed": decision.allowed, "reasons": decision.reasons},
        )
        self.db.add(order)
        self.db.flush()
        account.current_cash -= quantity * price
        account.current_equity = account.current_cash + quantity * price
        position = PaperPosition(
            paper_account_id=account.id,
            paper_bot_id=bot.id,
            symbol_ref=symbol_ref,
            side="long",
            quantity=quantity,
            average_entry_price=price,
            market_value=quantity * price,
            realized_pnl=0.0,
            unrealized_pnl=0.0,
            status="open",
            opened_at=datetime.now(timezone.utc),
        )
        self.db.add(position)
        self.db.flush()
        trade = PaperTrade(
            paper_account_id=account.id,
            paper_bot_id=bot.id,
            paper_order_id=order.id,
            symbol_ref=symbol_ref,
            executed_at=datetime.now(timezone.utc),
            price=price,
            quantity=quantity,
            fees=0.0,
            slippage=0.0,
            realized_pnl_effect=0.0,
        )
        self.db.add(trade)
        self.db.add(
            BotLogEntry(
                paper_bot_id=bot.id,
                paper_account_id=account.id,
                level="info",
                event_type="order_filled",
                message=f"Filled simulated order for {symbol_ref}",
                context_payload={"price": price, "quantity": quantity},
            )
        )
        self.db.commit()
        self.db.refresh(order)
        return order

    def manual_close_position(self, position: PaperPosition, close_price: float) -> PaperPosition:
        position.status = "closed"
        position.closed_at = datetime.now(timezone.utc)
        position.market_value = position.quantity * close_price
        position.realized_pnl = (close_price - position.average_entry_price) * position.quantity
        position.unrealized_pnl = 0.0
        self.db.commit()
        self.db.refresh(position)
        return position
