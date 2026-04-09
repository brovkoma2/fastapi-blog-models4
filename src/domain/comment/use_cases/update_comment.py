import logging
from typing import Optional

from src.infrastructure.database import database
from src.infrastructure.repositories import CommentRepository
from src.schemas.comments import CommentUpdate, CommentResponse
from src.core.exceptions.database_exceptions import CommentNotFoundException
from src.core.exceptions.domain_exceptions import CommentNotFoundByIdException

logger = logging.getLogger(__name__)


class UpdateCommentUseCase:
    def __init__(self):
        self._database = database
        self._repo = CommentRepository()

    async def execute(self, comment_id: int, comment_data: CommentUpdate) -> Optional[CommentResponse]:
        try:
            with self._database.session() as session:
                try:
                    comment = self._repo.get_by_id(session, comment_id)
                except CommentNotFoundException:
                    error = CommentNotFoundByIdException(comment_id=comment_id)
                    logger.error(f"Error: {error.get_detail()}")
                    raise error

                update_data = comment_data.model_dump(exclude_unset=True)
                for key, value in update_data.items():
                    if value is not None:
                        setattr(comment, key, value)

                session.commit()
                return CommentResponse.model_validate(comment)
        except CommentNotFoundException:
            raise