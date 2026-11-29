from __future__ import annotations

from app.database import SessionLocal
from app.paper_trading.accounts import PaperAccountService


def seed_default_paper_account() -> None:
    db = SessionLocal()
    try:
        service = PaperAccountService(db)
        if not service.list_accounts():
            service.create_account()
    finally:
        db.close()


if __name__ == "__main__":
    seed_default_paper_account()
