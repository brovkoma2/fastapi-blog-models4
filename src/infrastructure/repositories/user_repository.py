import logging
from typing import Optional, List
from sqlalchemy.orm import Session

from src.models import User
from src.core.exceptions.database_exceptions import UserNotFoundException

logger = logging.getLogger(__name__)


class UserRepository:
    def __init__(self):
        self._model = User

    def get_by_username(self, session: Session, username: str) -> Optional[User]:
        return session.query(self._model).filter(self._model.username == username).first()

    def get_by_id(self, session: Session, user_id: int) -> User:
        user = session.query(self._model).filter(self._model.id == user_id).first()
        if not user:
            raise UserNotFoundException()
        return user

    def get_by_email(self, session: Session, email: str) -> Optional[User]:
        return session.query(self._model).filter(self._model.email == email).first()

    def get_all(self, session: Session, skip: int = 0, limit: int = 10) -> List[User]:
        return session.query(self._model).offset(skip).limit(limit).all()

    def create(self, session: Session, **kwargs) -> User:
        user = self._model(**kwargs)
        session.add(user)
        session.flush()
        return user

    def update(self, session: Session, user: User, **kwargs) -> User:
        for key, value in kwargs.items():
            if value is not None:
                setattr(user, key, value)
        return user

    def delete(self, session: Session, user: User) -> None:
        session.delete(user)