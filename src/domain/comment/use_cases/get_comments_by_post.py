import logging
from typing import List

from src.infrastructure.database import database
from src.infrastructure.repositories import CommentRepository, PostRepository
from src.schemas.comments import CommentResponse
from src.core.exceptions.database_exceptions import PostNotFoundException
from src.core.exceptions.domain_exceptions import PostNotFoundByIdException

logger = logging.getLogger(__name__)


class GetCommentsByPostUseCase:
    def __init__(self):
        self._database = database
        self._repo = CommentRepository()
        self._post_repo = PostRepository()

    async def execute(self, post_id: int) -> List[CommentResponse]:
        try:
            with self._database.session() as session:
                try:
                    self._post_repo.get_by_id(session, post_id)
                except PostNotFoundException:
                    error = PostNotFoundByIdException(post_id=post_id)
                    logger.error(f"Error: {error.get_detail()}")
                    raise error

                comments = self._repo.get_by_post(session, post_id)
                return [CommentResponse.model_validate(comment) for comment in comments]
        except PostNotFoundException:
            raise