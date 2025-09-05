from pydantic import BaseModel
from datetime import datetime

class Post(BaseModel):
  body: str
  id: int 
  timestamp: datetime
  user: str

class SubmitPost(BaseModel):
  body: str