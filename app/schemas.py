from __future__ import annotations
from datetime import datetime
from pydantic import BaseModel, Field


class PostBase(BaseModel):
    user: int = Field(..., ge=0)
    body: str = Field(..., min_length=1)


class PostCreate(PostBase):
    pass


class PostUpdate(BaseModel):
    user: int | None = Field(None, ge=0)
    body: str | None = Field(None, min_length=1)


class PostRead(BaseModel):
    id: int
    user: int
    body: str
    created_at: datetime

    model_config = {"from_attributes": True}
