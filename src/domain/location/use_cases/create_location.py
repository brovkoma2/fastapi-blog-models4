import logging

from src.infrastructure.database import database
from src.infrastructure.repositories import LocationRepository
from src.schemas.locations import LocationCreate, LocationResponse

logger = logging.getLogger(__name__)


class CreateLocationUseCase:
    def __init__(self):
        self._database = database
        self._repo = LocationRepository()

    async def execute(self, location_data: LocationCreate) -> LocationResponse:
        with self._database.session() as session:
            location = self._repo.create(
                session,
                name=location_data.name,
                is_published=True
            )
            session.commit()
            return LocationResponse.model_validate(location)