import logging

from src.infrastructure.database import database
from src.infrastructure.repositories import UserRepository
from src.core.exceptions.database_exceptions import UserNotFoundException
from src.core.exceptions.domain_exceptions import UserNotFoundByIdException

logger = logging.getLogger(__name__)


class DeleteUserUseCase:
    def __init__(self):
        self._database = database
        self._repo = UserRepository()

    async def execute(self, user_id: int) -> bool:
        try:
            with self._database.session() as session:
                try:
                    user = self._repo.get_by_id(session, user_id)
                except UserNotFoundException:
                    error = UserNotFoundByIdException(user_id=user_id)
                    logger.error(f"Error: {error.get_detail()}")
                    raise error

                self._repo.delete(session, user)
                session.commit()
                return True
        except UserNotFoundException:
            raise