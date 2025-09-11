from pydantic import BaseModel
from datetime import datetime

class Post(BaseModel):
    body: str
    id: int
    timestamp: datetime
    user: str


class SubmitPost(BaseModel):
    body: str


class User(BaseModel):
    id: int
    username: str
    password: str
    bio: str | None = None
    admin: bool = False


class PostStatus(BaseModel):
    code: int = 200
    success: bool = True
    msg: str = ""
    type: str | None = None
    obj: Post | BaseModel | None = None

