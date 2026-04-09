import logging

from src.infrastructure.database import database
from src.infrastructure.repositories import CategoryRepository
from src.schemas.categories import CategoryUpdate, CategoryResponse
from src.core.exceptions.database_exceptions import CategoryNotFoundException
from src.core.exceptions.domain_exceptions import (
    CategoryNotFoundByIdException,
    CategorySlugIsNotUniqueException
)

logger = logging.getLogger(__name__)


class UpdateCategoryUseCase:
    def __init__(self):
        self._database = database
        self._repo = CategoryRepository()

    async def execute(self, category_id: int, category_data: CategoryUpdate) -> CategoryResponse:
        try:
            with self._database.session() as session:
                try:
                    category = self._repo.get_by_id(session, category_id)
                except CategoryNotFoundException:
                    error = CategoryNotFoundByIdException(category_id=category_id)
                    logger.error(f"Error: {error.get_detail()}")
                    raise error

                update_data = category_data.model_dump(exclude_unset=True)

                if "slug" in update_data:
                    existing = self._repo.get_by_slug(session, update_data["slug"])
                    if existing and existing.id != category_id:
                        error = CategorySlugIsNotUniqueException(slug=update_data["slug"])
                        logger.error(f"Error: {error.get_detail()}")
                        raise error

                for key, value in update_data.items():
                    if value is not None:
                        setattr(category, key, value)

                session.commit()
                return CategoryResponse.model_validate(category)
        except CategoryNotFoundException:
            raise