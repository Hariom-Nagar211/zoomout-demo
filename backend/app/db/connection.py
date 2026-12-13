import sqlite3
from contextlib import contextmanager
from pathlib import Path
from typing import Iterator

from app.db.schema import SCHEMA, SEED_PRODUCTS

DB_PATH = Path(__file__).resolve().parents[2] / "shop.db"


@contextmanager
def connect() -> Iterator[sqlite3.Connection]:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()


def init_db() -> None:
    with connect() as conn:
        conn.executescript(SCHEMA)
        if conn.execute("SELECT COUNT(*) FROM products").fetchone()[0] == 0:
            conn.executemany(
                "INSERT INTO products (name, price_cents, stock) VALUES (?, ?, ?)",
                SEED_PRODUCTS,
            )
