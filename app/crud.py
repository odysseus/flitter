from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from . import models, schemas


async def create_post(db: AsyncSession, data: schemas.PostCreate) -> models.Post:
    obj = models.Post(user=data.user, body=data.body)
    db.add(obj)
    await db.flush()        # assign PK
    await db.commit()       # persist
    await db.refresh(obj)   # load defaults (created_at)
    return obj


async def get_post(db: AsyncSession, post_id: int) -> models.Post | None:
    return await db.get(models.Post, post_id)


async def list_posts(db: AsyncSession, skip: int = 0, limit: int = 50) -> list[models.Post]:
    stmt = select(models.Post).offset(skip).limit(limit)
    res = await db.execute(stmt)
    return list(res.scalars().all())


async def update_post(db: AsyncSession, post_id: int, data: schemas.PostUpdate) -> models.Post | None:
    obj = await db.get(models.Post, post_id)
    if not obj:
        return None
    if data.user is not None:
        obj.user = data.user
    if data.body is not None:
        obj.body = data.body
    await db.commit()
    await db.refresh(obj)
    return obj


async def delete_post(db: AsyncSession, post_id: int) -> bool:
    obj = await db.get(models.Post, post_id)
    if not obj:
        return False
    await db.delete(obj)
    await db.commit()
    return True
