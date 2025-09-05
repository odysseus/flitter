from fastapi import FastAPI, HTTPException
from datetime import datetime, timezone
from typing import Any
from models import Post, SubmitPost

app = FastAPI()
messages: list[Post] = []
msg_id: int = 0


@app.get('/')
def root() -> dict[str, str]:
    return {"Hello": "World"}


@app.get('/messages')
def get_messages(page_limit: int=10, page: int=1) -> list[Post]:
    start = (page - 1) * page_limit
    end = start + page_limit
    return messages[start:end]


@app.post('/messages')
def post_message(user: str, data: SubmitPost) -> Post:
    global msg_id
    msg_id += 1

    p = Post(
        id=msg_id,
        timestamp=datetime.now(timezone.utc),
        user=user,
        body=data.body
    )

    messages.append(p)
    return p


@app.get('/message/{msg_id}')
def get_message(msg_id: int) -> Post:
    for msg in messages:
        if msg.id == msg_id:
            return msg
    
    raise HTTPException(status_code=404, detail=f"Message {msg_id} not found.")