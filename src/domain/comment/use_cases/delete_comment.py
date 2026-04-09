import logging

from src.infrastructure.database import database
from src.infrastructure.repositories import CommentRepository
from src.core.exceptions.database_exceptions import CommentNotFoundException
from src.core.exceptions.domain_exceptions import CommentNotFoundByIdException

logger = logging.getLogger(__name__)


class DeleteCommentUseCase:
    def __init__(self):
        self._database = database
        self._repo = CommentRepository()

    async def execute(self, comment_id: int) -> bool:
        try:
            with self._database.session() as session:
                try:
                    comment = self._repo.get_by_id(session, comment_id)
                except CommentNotFoundException:
                    error = CommentNotFoundByIdException(comment_id=comment_id)
                    logger.error(f"Error: {error.get_detail()}")
                    raise error

                self._repo.delete(session, comment)
                session.commit()
                return True
        except CommentNotFoundException:
            raise