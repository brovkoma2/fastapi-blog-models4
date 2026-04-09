import logging

from src.infrastructure.database import database
from src.infrastructure.repositories import UserRepository
from src.schemas.users import UserResponse
from src.core.exceptions.database_exceptions import UserNotFoundException
from src.core.exceptions.domain_exceptions import UserNotFoundByIdException

logger = logging.getLogger(__name__)


class GetUserByIdUseCase:
    def __init__(self):
        self._database = database
        self._repo = UserRepository()

    async def execute(self, user_id: int) -> UserResponse:
        try:
            with self._database.session() as session:
                user = self._repo.get_by_id(session, user_id)
                return UserResponse.model_validate(user)
        except UserNotFoundException:
            error = UserNotFoundByIdException(user_id=user_id)
            logger.error(f"Error: {error.get_detail()}")
            raise error