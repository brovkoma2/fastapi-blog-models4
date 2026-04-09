from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional


class CommentBase(BaseModel):
    text: str


class CommentCreate(CommentBase):
    post_id: int


class CommentUpdate(BaseModel):
    text: Optional[str] = None


class CommentResponse(CommentBase):
    id: int
    post_id: int
    author_id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)