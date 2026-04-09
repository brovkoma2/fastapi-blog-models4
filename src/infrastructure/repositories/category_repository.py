import logging
from typing import Optional, List
from sqlalchemy.orm import Session

from src.models import Category
from src.core.exceptions.database_exceptions import CategoryNotFoundException

logger = logging.getLogger(__name__)


class CategoryRepository:
    def __init__(self):
        self._model = Category

    def get_by_id(self, session: Session, category_id: int) -> Category:
        category = session.query(self._model).filter(self._model.id == category_id).first()
        if not category:
            raise CategoryNotFoundException()
        return category

    def get_by_slug(self, session: Session, slug: str) -> Optional[Category]:
        return session.query(self._model).filter(self._model.slug == slug).first()

    def get_all(self, session: Session, skip: int = 0, limit: int = 10) -> List[Category]:
        return session.query(self._model).offset(skip).limit(limit).all()

    def create(self, session: Session, **kwargs) -> Category:
        category = self._model(**kwargs)
        session.add(category)
        session.flush()
        return category

    def update(self, session: Session, category: Category, **kwargs) -> Category:
        for key, value in kwargs.items():
            if value is not None:
                setattr(category, key, value)
        return category

    def delete(self, session: Session, category: Category) -> None:
        session.delete(category)