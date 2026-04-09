import logging

from src.infrastructure.database import database
from src.infrastructure.repositories import UserRepository
from src.schemas.users import UserUpdate, UserResponse
from src.core.exceptions.database_exceptions import UserNotFoundException
from src.core.exceptions.domain_exceptions import (
    UserNotFoundByIdException,
    UserLoginIsNotUniqueException,
    UserEmailIsNotUniqueException
)

logger = logging.getLogger(__name__)


class UpdateUserUseCase:
    def __init__(self):
        self._database = database
        self._repo = UserRepository()

    async def execute(self, user_id: int, user_data: UserUpdate) -> UserResponse:
        try:
            with self._database.session() as session:
                try:
                    user = self._repo.get_by_id(session, user_id)
                except UserNotFoundException:
                    error = UserNotFoundByIdException(user_id=user_id)
                    logger.error(f"Error: {error.get_detail()}")
                    raise error

                update_data = user_data.model_dump(exclude_unset=True)

                if "login" in update_data:
                    new_username = update_data.pop("login")
                    existing = self._repo.get_by_username(session, new_username)
                    if existing and existing.id != user_id:
                        error = UserLoginIsNotUniqueException(login=new_username)
                        logger.error(f"Error: {error.get_detail()}")
                        raise error
                    update_data["username"] = new_username

                if "email" in update_data:
                    existing = self._repo.get_by_email(session, update_data["email"])
                    if existing and existing.id != user_id:
                        error = UserEmailIsNotUniqueException(email=update_data["email"])
                        logger.error(f"Error: {error.get_detail()}")
                        raise error

                for key, value in update_data.items():
                    if value is not None:
                        setattr(user, key, value)

                session.commit()
                return UserResponse.model_validate(user)
        except UserNotFoundException:
            raise