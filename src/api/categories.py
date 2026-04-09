import logging
from fastapi import APIRouter, Depends, HTTPException, status
from typing import List

from src.schemas.categories import CategoryCreate, CategoryResponse, CategoryUpdate
from src.api.depends import (
    get_categories_use_case,
    get_category_by_id_use_case,
    get_create_category_use_case,
    get_update_category_use_case,
    get_delete_category_use_case,
)
from src.domain.category.use_cases import (
    GetCategoriesUseCase,
    GetCategoryByIdUseCase,
    CreateCategoryUseCase,
    UpdateCategoryUseCase,
    DeleteCategoryUseCase,
)
from src.core.exceptions.domain_exceptions import DomainException

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/categories", tags=["Categories"])


@router.get("/", response_model=List[CategoryResponse])
async def get_categories(
    skip: int = 0,
    limit: int = 10,
    use_case: GetCategoriesUseCase = Depends(get_categories_use_case),
):
    try:
        return await use_case.execute(skip, limit)
    except DomainException as e:
        logger.error(f"Domain error: {e.get_detail()}")
        raise HTTPException(status_code=404, detail=e.get_detail())


@router.get("/{category_id}", response_model=CategoryResponse)
async def get_category(
    category_id: int,
    use_case: GetCategoryByIdUseCase = Depends(get_category_by_id_use_case),
):
    try:
        return await use_case.execute(category_id)
    except DomainException as e:
        logger.error(f"Domain error: {e.get_detail()}")
        raise HTTPException(status_code=404, detail=e.get_detail())


@router.post("/", response_model=CategoryResponse, status_code=status.HTTP_201_CREATED)
async def create_category(
    category_data: CategoryCreate,
    use_case: CreateCategoryUseCase = Depends(get_create_category_use_case),
):
    try:
        return await use_case.execute(category_data)
    except DomainException as e:
        logger.error(f"Domain error: {e.get_detail()}")
        raise HTTPException(status_code=409, detail=e.get_detail())


@router.put("/{category_id}", response_model=CategoryResponse)
async def update_category(
    category_id: int,
    category_data: CategoryUpdate,
    use_case: UpdateCategoryUseCase = Depends(get_update_category_use_case),
):
    try:
        return await use_case.execute(category_id, category_data)
    except DomainException as e:
        logger.error(f"Domain error: {e.get_detail()}")
        raise HTTPException(status_code=404, detail=e.get_detail())


@router.delete("/{category_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_category(
    category_id: int,
    use_case: DeleteCategoryUseCase = Depends(get_delete_category_use_case),
):
    try:
        await use_case.execute(category_id)
        return None
    except DomainException as e:
        logger.error(f"Domain error: {e.get_detail()}")
        raise HTTPException(status_code=404, detail=e.get_detail())