from __future__ import annotations

from datetime import datetime, timezone
from sqlalchemy import Integer, Text, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column
from .database import Base


def utcnow() -> datetime:
    # Stored as UTC; SQLite itself is naive but we keep UTC in app.
    return datetime.now(timezone.utc)


class Post(Base):
    __tablename__ = "posts"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    user: Mapped[int] = mapped_column(Integer, index=True, nullable=False)
    body: Mapped[str] = mapped_column(Text, nullable=False)
    # Use server_default for DB-side default (works for most engines);
    # for SQLite, func.now() yields local time; we still set from app on insert.
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=utcnow,
        server_default=func.now(),
    )
