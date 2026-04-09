import logging

from src.infrastructure.database import database
from src.infrastructure.repositories import LocationRepository
from src.schemas.locations import LocationResponse
from src.core.exceptions.database_exceptions import LocationNotFoundException
from src.core.exceptions.domain_exceptions import LocationNotFoundByIdException

logger = logging.getLogger(__name__)


class GetLocationByIdUseCase:
    def __init__(self):
        self._database = database
        self._repo = LocationRepository()

    async def execute(self, location_id: int) -> LocationResponse:
        try:
            with self._database.session() as session:
                location = self._repo.get_by_id(session, location_id)
                return LocationResponse.model_validate(location)
        except LocationNotFoundException:
            error = LocationNotFoundByIdException(location_id=location_id)
            logger.error(f"Error: {error.get_detail()}")
            raise error