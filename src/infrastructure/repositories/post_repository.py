import logging
from sqlalchemy.orm import Session
from sqlalchemy import desc

from src.models import Post
from src.core.exceptions.database_exceptions import PostNotFoundException

logger = logging.getLogger(__name__)


class PostRepository:
    def __init__(self):
        self._model = Post

    def get_by_id(self, session: Session, post_id: int) -> Post:
        post = session.query(self._model).filter(self._model.id == post_id).first()
        if not post:
            raise PostNotFoundException()
        return post

    def get_all(self, session: Session, skip: int = 0, limit: int = 10):
        return session.query(self._model).order_by(desc(self._model.pub_date)).offset(skip).limit(limit).all()

    def create(self, session: Session, **kwargs) -> Post:
        post = self._model(**kwargs)
        session.add(post)
        session.flush()
        return post

    def update(self, session: Session, post: Post, **kwargs) -> Post:
        for key, value in kwargs.items():
            if value is not None:
                setattr(post, key, value)
        return post

    def delete(self, session: Session, post: Post) -> None:
        session.delete(post)