from __future__ import annotations

from app.database import SessionLocal
from app.paper_trading.worker import PaperWorker


def run_once() -> list[int]:
    db = SessionLocal()
    try:
        worker = PaperWorker(db)
        return worker.evaluate_running_bots()
    finally:
        db.close()


if __name__ == "__main__":
    print(run_once())
