from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.paper_accounts import PaperAccount


class PaperAccountService:
    def __init__(self, db: Session):
        self.db = db

    def list_accounts(self) -> list[PaperAccount]:
        return list(self.db.scalars(select(PaperAccount).order_by(PaperAccount.created_at.asc())))

    def create_account(self, name: str = "Default Paper Account", base_currency: str = "USD", starting_cash: float = 10000.0) -> PaperAccount:
        account = PaperAccount(
            name=name,
            base_currency=base_currency,
            starting_cash=starting_cash,
            current_cash=starting_cash,
            current_equity=starting_cash,
            status="active",
        )
        self.db.add(account)
        self.db.commit()
        self.db.refresh(account)
        return account

    def get_account(self, paper_account_id: int) -> PaperAccount:
        account = self.db.get(PaperAccount, paper_account_id)
        if account is None:
            raise ValueError(f"Paper account {paper_account_id} was not found")
        return account
