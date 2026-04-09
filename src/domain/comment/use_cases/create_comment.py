import logging

from src.infrastructure.database import database
from src.infrastructure.repositories import CommentRepository, PostRepository, UserRepository
from src.schemas.comments import CommentCreate, CommentResponse
from src.core.exceptions.database_exceptions import PostNotFoundException, UserNotFoundException
from src.core.exceptions.domain_exceptions import PostNotFoundByIdException, UserNotFoundByIdException

logger = logging.getLogger(__name__)


class CreateCommentUseCase:
    def __init__(self):
        self._database = database
        self._repo = CommentRepository()
        self._post_repo = PostRepository()
        self._user_repo = UserRepository()

    async def execute(self, comment_data: CommentCreate, author_id: int) -> CommentResponse:
        try:
            with self._database.session() as session:
                try:
                    self._post_repo.get_by_id(session, comment_data.post_id)
                except PostNotFoundException:
                    error = PostNotFoundByIdException(post_id=comment_data.post_id)
                    logger.error(f"Error: {error.get_detail()}")
                    raise error

                try:
                    self._user_repo.get_by_id(session, author_id)
                except UserNotFoundException:
                    error = UserNotFoundByIdException(user_id=author_id)
                    logger.error(f"Error: {error.get_detail()}")
                    raise error

                comment = self._repo.create(
                    session,
                    text=comment_data.text,
                    post_id=comment_data.post_id,
                    author_id=author_id
                )
                session.commit()

                logger.info(
                    f"Comment created: id={comment.id}, post_id={comment.post_id}, author_id={comment.author_id}")
                return CommentResponse.model_validate(comment)

        except (PostNotFoundException, UserNotFoundException):
            raise
        except Exception as e:
            logger.error(f"Unexpected error in CreateCommentUseCase: {str(e)}", exc_info=True)
            raise