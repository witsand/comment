from __future__ import annotations

import sqlite3
from pathlib import Path

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field


DB_PATH = Path(__file__).with_name("comments.db")


def _db() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS comments (
          code TEXT PRIMARY KEY,
          comment TEXT NOT NULL
        )
        """
    )
    return conn


app = FastAPI(title="Comment API", version="1.0.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class SaveRequest(BaseModel):
    code: str = Field(min_length=1, max_length=256)
    comment: str = Field(min_length=1, max_length=10000)


@app.put("/save")
def save(req: SaveRequest):
    try:
        with _db() as conn:
            conn.execute(
                "INSERT INTO comments(code, comment) VALUES(?, ?) "
                "ON CONFLICT(code) DO UPDATE SET comment=excluded.comment",
                (req.code, req.comment),
            )
        return {"ok": True}
    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=f"db_error: {e}") from e


@app.get("/get")
def get(code: str = Query(min_length=1, max_length=256)):
    try:
        with _db() as conn:
            row = conn.execute(
                "SELECT comment FROM comments WHERE code = ?",
                (code,),
            ).fetchone()
    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=f"db_error: {e}") from e

    if row is None:
        raise HTTPException(status_code=404, detail="not_found")
    return {"code": code, "comment": row[0]}
