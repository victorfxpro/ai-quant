from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.paper_accounts import PaperAccount
from app.models.paper_positions import PaperPosition


class PortfolioService:
    def __init__(self, db: Session):
        self.db = db

    def current_state(self) -> dict:
        accounts = list(self.db.scalars(select(PaperAccount)))
        positions = list(self.db.scalars(select(PaperPosition).where(PaperPosition.status == "open")))
        total_cash = sum(account.current_cash for account in accounts)
        total_equity = sum(account.current_equity for account in accounts)
        allocation_by_asset = {position.symbol_ref: position.market_value for position in positions}
        allocation_by_market = {"simulated": sum(position.market_value for position in positions)}
        return {
            "accounts": len(accounts),
            "open_positions": len(positions),
            "total_cash": total_cash,
            "total_equity": total_equity,
            "allocation_by_asset": allocation_by_asset,
            "allocation_by_market": allocation_by_market,
        }
