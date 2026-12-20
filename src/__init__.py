from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.responses import RedirectResponse
app = FastAPI()


class Transaction(BaseModel):
   id: int
   description: str
   amount: float


TRANSACTIONS = [
   Transaction(id=1, description="Research", amount=-4.50),
   Transaction(id=2, description="Salary", amount=3200.00),
]
@app.get("/", include_in_schema=False)
def root():
    return RedirectResponse("/docs")

@app.get("/api/health")
def health():
   return {"status": "ok"}


@app.get("/api/transactions")
def list_transactions() -> list[Transaction]:
   return TRANSACTIONS