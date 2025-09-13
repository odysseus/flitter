from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.schemas import PostCreate, PostUpdate, PostRead
from app.controllers import posts as posts_ctrl

router = APIRouter()

@router.post("", response_model=PostRead, status_code=status.HTTP_201_CREATED)
async def create_post(payload: PostCreate, db: AsyncSession = Depends(get_db)):
    return await posts_ctrl.create_post(db, payload)

@router.get("", response_model=list[PostRead])
async def list_posts(skip: int = 0, limit: int = 50, db: AsyncSession = Depends(get_db)):
    return await posts_ctrl.list_posts(db, skip=skip, limit=limit)

@router.get("/{post_id}", response_model=PostRead)
async def get_post(post_id: int, db: AsyncSession = Depends(get_db)):
    obj = await posts_ctrl.get_post(db, post_id)
    if not obj:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")
    return obj

@router.patch("/{post_id}", response_model=PostRead)
async def update_post(post_id: int, payload: PostUpdate, db: AsyncSession = Depends(get_db)):
    obj = await posts_ctrl.update_post(db, post_id, payload)
    if not obj:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")
    return obj

@router.delete("/{post_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_post(post_id: int, db: AsyncSession = Depends(get_db)):
    ok = await posts_ctrl.delete_post(db, post_id)
    if not ok:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")
    return None
