import logging
from typing import Optional

from src.infrastructure.database import database
from src.infrastructure.repositories import LocationRepository
from src.schemas.locations import LocationUpdate, LocationResponse
from src.core.exceptions.database_exceptions import LocationNotFoundException
from src.core.exceptions.domain_exceptions import LocationNotFoundByIdException

logger = logging.getLogger(__name__)


class UpdateLocationUseCase:
    def __init__(self):
        self._database = database
        self._repo = LocationRepository()

    async def execute(self, location_id: int, location_data: LocationUpdate) -> Optional[LocationResponse]:
        try:
            with self._database.session() as session:
                try:
                    location = self._repo.get_by_id(session, location_id)
                except LocationNotFoundException:
                    error = LocationNotFoundByIdException(location_id=location_id)
                    logger.error(f"Error: {error.get_detail()}")
                    raise error

                update_data = location_data.model_dump(exclude_unset=True)
                for key, value in update_data.items():
                    if value is not None:
                        setattr(location, key, value)

                session.commit()
                return LocationResponse.model_validate(location)
        except LocationNotFoundException:
            raise