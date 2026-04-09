import logging

from src.infrastructure.database import database
from src.infrastructure.repositories import CategoryRepository
from src.schemas.categories import CategoryCreate, CategoryResponse
from src.core.exceptions.domain_exceptions import CategorySlugIsNotUniqueException

logger = logging.getLogger(__name__)


class CreateCategoryUseCase:
    def __init__(self):
        self._database = database
        self._repo = CategoryRepository()

    async def execute(self, category_data: CategoryCreate) -> CategoryResponse:
        with self._database.session() as session:
            if self._repo.get_by_slug(session, category_data.slug):
                error = CategorySlugIsNotUniqueException(slug=category_data.slug)
                logger.error(f"Error: {error.get_detail()}")
                raise error

            category = self._repo.create(
                session,
                title=category_data.title,
                description=category_data.description,
                slug=category_data.slug,
                is_published=True
            )
            session.commit()
            return CategoryResponse.model_validate(category)