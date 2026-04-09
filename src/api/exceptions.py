from fastapi import HTTPException, status
from src.core.exceptions.domain_exceptions import (
    DomainException,
    UserNotFoundByLoginException,
    UserNotFoundByIdException,
    UserLoginIsNotUniqueException,
    UserEmailIsNotUniqueException,
    CategoryNotFoundByIdException,
    CategorySlugIsNotUniqueException,
    PostNotFoundByIdException,
    CommentNotFoundByIdException,
    LocationNotFoundByIdException,
)
from src.infrastructure.logging import logger


def handle_domain_error(error: DomainException) -> HTTPException:
    logger.error(f"Domain error: {error.get_detail()}")

    if isinstance(error, (UserNotFoundByLoginException,
                          UserNotFoundByIdException,
                          CategoryNotFoundByIdException,
                          PostNotFoundByIdException,
                          CommentNotFoundByIdException,
                          LocationNotFoundByIdException)):
        return HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "error": "not_found",
                "message": error.get_detail()
            }
        )

    if isinstance(error, (UserLoginIsNotUniqueException,
                          UserEmailIsNotUniqueException,
                          CategorySlugIsNotUniqueException)):
        return HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail={
                "error": "already_exists",
                "message": error.get_detail()
            }
        )

    return HTTPException(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        detail={
            "error": "internal_error",
            "message": "An internal error occurred. Please try again later."
        }
    )