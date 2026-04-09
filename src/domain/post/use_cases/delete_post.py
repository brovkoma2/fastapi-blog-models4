import logging

from src.infrastructure.database import database
from src.infrastructure.repositories import PostRepository, CommentRepository
from src.core.exceptions.database_exceptions import PostNotFoundException
from src.core.exceptions.domain_exceptions import PostNotFoundByIdException

logger = logging.getLogger(__name__)


class DeletePostUseCase:
    def __init__(self):
        self._database = database
        self._repo = PostRepository()
        self._comment_repo = CommentRepository()

    async def execute(self, post_id: int) -> bool:
        try:
            with self._database.session() as session:
                try:
                    post = self._repo.get_by_id(session, post_id)
                except PostNotFoundException:
                    error = PostNotFoundByIdException(post_id=post_id)
                    logger.error(f"Error: {error.get_detail()}")
                    raise error

                comments = self._comment_repo.get_by_post(session, post_id)
                for comment in comments:
                    self._comment_repo.delete(session, comment)

                self._repo.delete(session, post)
                session.commit()
                return True
        except PostNotFoundException:
            raise