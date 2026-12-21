import sqlite3
from pathlib import Path

from fastapi import FastAPI
from pydantic import BaseModel, computed_field

DB = Path(__file__).parent / "data.db"

app = FastAPI()


class Transaction(BaseModel):
    id: int
    description: str
    amount: float
    category: str = "other"

    @computed_field
    @property
    def direction(self) -> str:
        return "debit" if self.amount < 0 else "credit"


class TransactionIn(BaseModel):
    description: str
    amount: float
    category: str = "other"


def connect() -> sqlite3.Connection:
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    with connect() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS transactions
            (
                id
                INTEGER
                PRIMARY
                KEY
                AUTOINCREMENT,
                description
                TEXT
                NOT
                NULL,
                amount
                REAL
                NOT
                NULL,
                category
                TEXT
                NOT
                NULL
                DEFAULT
                'other',
                direction
                TEXT
                NOT
                NULL
                DEFAULT
                'debit'
            )
            """,
        )
        if conn.execute("SELECT COUNT(*) FROM transactions").fetchone()[0] == 0:
            conn.executemany(
                "INSERT INTO transactions (description, amount, category) VALUES (?, "
                "?, ?)",
                [("Coffee", -4.50, "food"), ("Salary", 3200.00, "salary")],
            )


init_db()


@app.get("/api/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/api/transactions")
def list_transactions() -> list[Transaction]:
    with connect() as conn:
        rows = conn.execute(
            "SELECT id, description, amount, category FROM transactions ORDER BY id",
        ).fetchall()
    return [Transaction(**dict(row)) for row in rows]


@app.post("/api/transactions", status_code=201)
def create_transaction(t: TransactionIn) -> Transaction:
    with connect() as conn:
        cur = conn.execute(
            "INSERT INTO transactions (description, amount, category) VALUES (?, ?, ?)",
            (t.description, t.amount, t.category),
        )
        new_id = cur.lastrowid
    assert new_id is not None
    return Transaction(id=new_id, **t.model_dump())
