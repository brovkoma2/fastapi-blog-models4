import logging

from src.infrastructure.database import database
from src.infrastructure.repositories import PostRepository
from src.schemas.posts import PostResponse
from src.core.exceptions.database_exceptions import PostNotFoundException
from src.core.exceptions.domain_exceptions import PostNotFoundByIdException

logger = logging.getLogger(__name__)


class GetPostByIdUseCase:
    def __init__(self):
        self._database = database
        self._repo = PostRepository()

    async def execute(self, post_id: int) -> PostResponse:
        try:
            with self._database.session() as session:
                post = self._repo.get_by_id(session, post_id)
                return PostResponse.model_validate(post)
        except PostNotFoundException:
            error = PostNotFoundByIdException(post_id=post_id)
            logger.error(f"Error: {error.get_detail()}")
            raise error