import logging
from datetime import datetime

from src.infrastructure.database import database
from src.infrastructure.repositories import PostRepository, UserRepository, CategoryRepository
from src.schemas.posts import PostCreate, PostResponse
from src.core.exceptions.database_exceptions import UserNotFoundException, CategoryNotFoundException
from src.core.exceptions.domain_exceptions import UserNotFoundByIdException, CategoryNotFoundByIdException

logger = logging.getLogger(__name__)


class CreatePostUseCase:
    def __init__(self):
        self._database = database
        self._repo = PostRepository()
        self._user_repo = UserRepository()
        self._category_repo = CategoryRepository()

    async def execute(self, post_data: PostCreate, author_id: int) -> PostResponse:
        try:
            with self._database.session() as session:
                try:
                    self._user_repo.get_by_id(session, author_id)
                except UserNotFoundException:
                    error = UserNotFoundByIdException(user_id=author_id)
                    logger.error(f"Error: {error.get_detail()}")
                    raise error

                try:
                    self._category_repo.get_by_id(session, post_data.category_id)
                except CategoryNotFoundException:
                    error = CategoryNotFoundByIdException(category_id=post_data.category_id)
                    logger.error(f"Error: {error.get_detail()}")
                    raise error

                post = self._repo.create(
                    session,
                    title=post_data.title,
                    text=post_data.text,
                    pub_date=post_data.pub_date or datetime.now(),
                    author_id=author_id,
                    category_id=post_data.category_id,
                    location_id=post_data.location_id
                )
                session.commit()
                return PostResponse.model_validate(post)
        except (UserNotFoundException, CategoryNotFoundException):
            raise