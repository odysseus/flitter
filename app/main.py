from __future__ import annotations

from fastapi import FastAPI
from app.routes.posts import router as posts_router

app = FastAPI(title="Flitter - A Minimally Complex Scalable App")

# Mount routers
app.include_router(posts_router, prefix="/posts", tags=["posts"])

@app.get("/health", tags=["health"])
async def health() -> dict:
    return {"status": "ok"}
