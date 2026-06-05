import asyncio
import os
import asyncpg
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

DATABASE_URL = os.environ["DATABASE_URL"]


async def get_conn():
    for attempt in range(10):
        try:
            return await asyncpg.connect(DATABASE_URL)
        except Exception:
            if attempt == 9:
                raise
            await asyncio.sleep(3)


class ExpenseIn(BaseModel):
    name: str
    cost: float


@app.get("/expenses")
async def list_expenses():
    conn = await get_conn()
    try:
        rows = await conn.fetch("SELECT id, name, cost::float FROM expenses ORDER BY created_at DESC")
        return [dict(r) for r in rows]
    finally:
        await conn.close()


@app.post("/expenses", status_code=201)
async def create_expense(expense: ExpenseIn):
    conn = await get_conn()
    try:
        row = await conn.fetchrow(
            "INSERT INTO expenses (name, cost) VALUES ($1, $2) RETURNING id, name, cost::float",
            expense.name, expense.cost,
        )
        return dict(row)
    finally:
        await conn.close()


@app.delete("/expenses/{expense_id}", status_code=204)
async def delete_expense(expense_id: int):
    conn = await get_conn()
    try:
        result = await conn.execute("DELETE FROM expenses WHERE id = $1", expense_id)
        if result == "DELETE 0":
            raise HTTPException(status_code=404, detail="Not found")
    finally:
        await conn.close()
