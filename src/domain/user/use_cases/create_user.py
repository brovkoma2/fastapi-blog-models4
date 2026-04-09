import logging

from src.infrastructure.database import database
from src.infrastructure.repositories import UserRepository
from src.schemas.users import UserCreate, UserResponse
from src.core.exceptions.domain_exceptions import (
    UserLoginIsNotUniqueException,
    UserEmailIsNotUniqueException
)

logger = logging.getLogger(__name__)


class CreateUserUseCase:
    def __init__(self):
        self._database = database
        self._repo = UserRepository()

    async def execute(self, user_data: UserCreate) -> UserResponse:
        with self._database.session() as session:
            if self._repo.get_by_username(session, user_data.login):
                error = UserLoginIsNotUniqueException(login=user_data.login)
                logger.error(f"Error: {error.get_detail()}")
                raise error

            if self._repo.get_by_email(session, user_data.email):
                error = UserEmailIsNotUniqueException(email=user_data.email)
                logger.error(f"Error: {error.get_detail()}")
                raise error

            user = self._repo.create(
                session,
                username=user_data.login,
                email=user_data.email,
                password=user_data.password,
                is_active=True
            )
            session.commit()
            return UserResponse.model_validate(user)