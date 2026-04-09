import logging
from sqlalchemy.orm import Session

from src.models import Comment
from src.core.exceptions.database_exceptions import CommentNotFoundException

logger = logging.getLogger(__name__)


class CommentRepository:
    def __init__(self):
        self._model = Comment

    def get_by_id(self, session: Session, comment_id: int) -> Comment:
        comment = session.query(self._model).filter(self._model.id == comment_id).first()
        if not comment:
            raise CommentNotFoundException()
        return comment

    def get_by_post(self, session: Session, post_id: int):
        return session.query(self._model).filter(self._model.post_id == post_id).all()

    def create(self, session: Session, **kwargs) -> Comment:
        comment = self._model(**kwargs)
        session.add(comment)
        session.flush()
        return comment

    def update(self, session: Session, comment: Comment, **kwargs) -> Comment:
        for key, value in kwargs.items():
            if value is not None:
                setattr(comment, key, value)
        return comment

    def delete(self, session: Session, comment: Comment) -> None:
        session.delete(comment)