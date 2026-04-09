import logging
from fastapi import APIRouter, Depends, HTTPException, status
from typing import List

from src.schemas.users import UserCreate, UserResponse, UserUpdate
from src.api.depends import (
    get_users_use_case,
    get_user_by_id_use_case,
    get_create_user_use_case,
    get_update_user_use_case,
    get_delete_user_use_case,
)
from src.domain.user.use_cases import (
    GetUsersUseCase,
    GetUserByIdUseCase,
    CreateUserUseCase,
    UpdateUserUseCase,
    DeleteUserUseCase,
)
from src.core.exceptions.domain_exceptions import DomainException

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("/", response_model=List[UserResponse])
async def get_users(
    skip: int = 0,
    limit: int = 10,
    use_case: GetUsersUseCase = Depends(get_users_use_case),
):
    try:
        return await use_case.execute(skip, limit)
    except DomainException as e:
        logger.error(f"Domain error: {e.get_detail()}")
        raise HTTPException(status_code=404, detail=e.get_detail())


@router.get("/{user_id}", response_model=UserResponse)
async def get_user(
    user_id: int,
    use_case: GetUserByIdUseCase = Depends(get_user_by_id_use_case),
):
    try:
        return await use_case.execute(user_id)
    except DomainException as e:
        logger.error(f"Domain error: {e.get_detail()}")
        raise HTTPException(status_code=404, detail=e.get_detail())


@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def create_user(
    user_data: UserCreate,
    use_case: CreateUserUseCase = Depends(get_create_user_use_case),
):
    try:
        return await use_case.execute(user_data)
    except DomainException as e:
        logger.error(f"Domain error: {e.get_detail()}")
        raise HTTPException(status_code=409, detail=e.get_detail())


@router.put("/{user_id}", response_model=UserResponse)
async def update_user(
    user_id: int,
    user_data: UserUpdate,
    use_case: UpdateUserUseCase = Depends(get_update_user_use_case),
):
    try:
        return await use_case.execute(user_id, user_data)
    except DomainException as e:
        logger.error(f"Domain error: {e.get_detail()}")
        raise HTTPException(status_code=404, detail=e.get_detail())


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(
    user_id: int,
    use_case: DeleteUserUseCase = Depends(get_delete_user_use_case),
):
    try:
        await use_case.execute(user_id)
        return None
    except DomainException as e:
        logger.error(f"Domain error: {e.get_detail()}")
        raise HTTPException(status_code=404, detail=e.get_detail())