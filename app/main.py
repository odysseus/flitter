from __future__ import annotations

from fastapi import FastAPI, Depends, HTTPException, status
from typing import Annotated
from sqlalchemy.ext.asyncio import AsyncSession

from .database import get_db, Base, engine
from . import crud, schemas

app = FastAPI(title="Posts API (FastAPI + Async SQLAlchemy + SQLite + Alembic)")

# NOTE: We’ll use Alembic migrations instead of create_all at startup.
# If you still want a safety net for local dev, uncomment the block below.
# @app.on_event("startup")
# async def on_startup() -> None:
#     async with engine.begin() as conn:
#         await conn.run_sync(Base.metadata.create_all)

DB = Annotated[AsyncSession, Depends(get_db)]


@app.get("/health", tags=["health"])
async def health() -> dict:
    return {"status": "ok"}


@app.post("/posts", response_model=schemas.PostRead, status_code=status.HTTP_201_CREATED, tags=["posts"])
async def create_post(payload: schemas.PostCreate, db: DB):
    return await crud.create_post(db, payload)


@app.get("/posts", response_model=list[schemas.PostRead], tags=["posts"])
async def list_posts(db: DB, skip: int = 0, limit: int = 50):
    return await crud.list_posts(db, skip=skip, limit=limit)


@app.get("/posts/{post_id}", response_model=schemas.PostRead, tags=["posts"])
async def get_post(post_id: int, db: DB):
    obj = await crud.get_post(db, post_id)
    if not obj:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")
    return obj


@app.patch("/posts/{post_id}", response_model=schemas.PostRead, tags=["posts"])
async def update_post(post_id: int, payload: schemas.PostUpdate, db: DB):
    obj = await crud.update_post(db, post_id, payload)
    if not obj:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")
    return obj


@app.delete("/posts/{post_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["posts"])
async def delete_post(post_id: int, db: DB):
    ok = await crud.delete_post(db, post_id)
    if not ok:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")
    return None
