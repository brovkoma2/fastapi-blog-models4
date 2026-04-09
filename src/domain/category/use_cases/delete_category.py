import logging

from src.infrastructure.database import database
from src.infrastructure.repositories import CategoryRepository
from src.core.exceptions.database_exceptions import CategoryNotFoundException
from src.core.exceptions.domain_exceptions import CategoryNotFoundByIdException

logger = logging.getLogger(__name__)


class DeleteCategoryUseCase:
    def __init__(self):
        self._database = database
        self._repo = CategoryRepository()

    async def execute(self, category_id: int) -> bool:
        try:
            with self._database.session() as session:
                try:
                    category = self._repo.get_by_id(session, category_id)
                except CategoryNotFoundException:
                    error = CategoryNotFoundByIdException(category_id=category_id)
                    logger.error(f"Error: {error.get_detail()}")
                    raise error

                self._repo.delete(session, category)
                session.commit()
                return True
        except CategoryNotFoundException:
            raise