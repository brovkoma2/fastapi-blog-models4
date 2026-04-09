import logging
from fastapi import APIRouter, Depends, HTTPException, status
from typing import List

from src.schemas.locations import LocationCreate, LocationResponse, LocationUpdate
from src.api.depends import (
    get_locations_use_case,
    get_location_by_id_use_case,
    get_create_location_use_case,
    get_update_location_use_case,
    get_delete_location_use_case,
)
from src.domain.location.use_cases import (
    GetLocationsUseCase,
    GetLocationByIdUseCase,
    CreateLocationUseCase,
    UpdateLocationUseCase,
    DeleteLocationUseCase,
)
from src.core.exceptions.domain_exceptions import DomainException

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/locations", tags=["Locations"])


@router.get("/", response_model=List[LocationResponse])
async def get_locations(
    skip: int = 0,
    limit: int = 10,
    use_case: GetLocationsUseCase = Depends(get_locations_use_case),
):
    try:
        return await use_case.execute(skip, limit)
    except DomainException as e:
        logger.error(f"Domain error: {e.get_detail()}")
        raise HTTPException(status_code=404, detail=e.get_detail())


@router.get("/{location_id}", response_model=LocationResponse)
async def get_location(
    location_id: int,
    use_case: GetLocationByIdUseCase = Depends(get_location_by_id_use_case),
):
    try:
        return await use_case.execute(location_id)
    except DomainException as e:
        logger.error(f"Domain error: {e.get_detail()}")
        raise HTTPException(status_code=404, detail=e.get_detail())


@router.post("/", response_model=LocationResponse, status_code=status.HTTP_201_CREATED)
async def create_location(
    location_data: LocationCreate,
    use_case: CreateLocationUseCase = Depends(get_create_location_use_case),
):
    try:
        return await use_case.execute(location_data)
    except DomainException as e:
        logger.error(f"Domain error: {e.get_detail()}")
        raise HTTPException(status_code=409, detail=e.get_detail())


@router.put("/{location_id}", response_model=LocationResponse)
async def update_location(
    location_id: int,
    location_data: LocationUpdate,
    use_case: UpdateLocationUseCase = Depends(get_update_location_use_case),
):
    try:
        location = await use_case.execute(location_id, location_data)
        if not location:
            raise HTTPException(status_code=404, detail="Location not found")
        return location
    except DomainException as e:
        logger.error(f"Domain error: {e.get_detail()}")
        raise HTTPException(status_code=404, detail=e.get_detail())


@router.delete("/{location_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_location(
    location_id: int,
    use_case: DeleteLocationUseCase = Depends(get_delete_location_use_case),
):
    try:
        await use_case.execute(location_id)
        return None
    except DomainException as e:
        logger.error(f"Domain error: {e.get_detail()}")
        raise HTTPException(status_code=404, detail=e.get_detail())