import logging
from typing import Optional

from src.infrastructure.database import database
from src.infrastructure.repositories import PostRepository, CategoryRepository, LocationRepository
from src.schemas.posts import PostResponse
from src.core.exceptions.database_exceptions import (PostNotFoundException, CategoryNotFoundException,
    LocationNotFoundException)
from src.core.exceptions.domain_exceptions import (PostNotFoundByIdException, CategoryNotFoundByIdException,
    LocationNotFoundByIdException)

logger = logging.getLogger(__name__)


class UpdatePostUseCase:
    def __init__(self):
        self._database = database
        self._repo = PostRepository()
        self._category_repo = CategoryRepository()
        self._location_repo = LocationRepository()

    async def execute(
            self,
            post_id: int,
            title: str = None,
            text: str = None,
            category_id: int = None,
            location_id: int = None
    ) -> Optional[PostResponse]:
        try:
            with self._database.session() as session:
                try:
                    post = self._repo.get_by_id(session, post_id)
                except PostNotFoundException:
                    error = PostNotFoundByIdException(post_id=post_id)
                    logger.error(f"Error: {error.get_detail()}")
                    raise error

                if category_id is not None:
                    try:
                        category = self._category_repo.get_by_id(session, category_id)
                    except CategoryNotFoundException:
                        error = CategoryNotFoundByIdException(category_id=category_id)
                        logger.error(f"Error: {error.get_detail()}")
                        raise error

                if location_id is not None:
                    try:
                        location = self._location_repo.get_by_id(session, location_id)
                    except LocationNotFoundException:
                        error = LocationNotFoundByIdException(location_id=location_id)
                        logger.error(f"Error: {error.get_detail()}")
                        raise error

                update_data = {}
                if title is not None:
                    update_data["title"] = title
                if text is not None:
                    update_data["text"] = text
                if category_id is not None:
                    update_data["category_id"] = category_id
                if location_id is not None:
                    update_data["location_id"] = location_id

                self._repo.update(session, post, **update_data)
                session.commit()
                return PostResponse.model_validate(post)
        except (PostNotFoundException, CategoryNotFoundException, LocationNotFoundException):
            raise