import logging

from src.infrastructure.database import database
from src.infrastructure.repositories import CategoryRepository
from src.schemas.categories import CategoryResponse
from src.core.exceptions.database_exceptions import CategoryNotFoundException
from src.core.exceptions.domain_exceptions import CategoryNotFoundByIdException

logger = logging.getLogger(__name__)


class GetCategoryByIdUseCase:
    def __init__(self):
        self._database = database
        self._repo = CategoryRepository()

    async def execute(self, category_id: int) -> CategoryResponse:
        try:
            with self._database.session() as session:
                category = self._repo.get_by_id(session, category_id)
                return CategoryResponse.model_validate(category)
        except CategoryNotFoundException:
            error = CategoryNotFoundByIdException(category_id=category_id)
            logger.error(f"Error: {error.get_detail()}")
            raise error