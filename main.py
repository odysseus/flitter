from fastapi import FastAPI, HTTPException
from datetime import datetime, timezone
from models import Post, SubmitPost, PostStatus
from typing import Annotated
from fastapi import Query

app = FastAPI()
messages: list[Post] = []
msg_id: int = 0


@app.get("/")
async def root() -> dict[str, str]:
    return {"Hello": "World"}


@app.get("/messages")
async def get_messages(page_limit: int = 10, page: int = 1) -> list[Post]:
    start = (page - 1) * page_limit
    end = start + page_limit
    return messages[start:end]


@app.post("/messages")
def post_message(
    user: Annotated[str, Query(min_length=3, max_length=24)], data: SubmitPost
) -> PostStatus:
    global msg_id
    msg_id += 1

    p = Post(id=msg_id, timestamp=datetime.now(timezone.utc), user=user, body=data.body)
    messages.append(p)

    return PostStatus(msg="Successfully posted", type="Post", obj=p)


@app.get("/message/{msg_id}")
async def get_message(msg_id: int) -> Post:
    for msg in messages:
        if msg.id == msg_id:
            return msg

    raise HTTPException(status_code=404, detail=f"Message {msg_id} not found.")


@app.get("/messages/{user}")
async def get_user_messages(user: str) -> list[Post]:
    return list(filter(lambda p: p.user == user, messages))
