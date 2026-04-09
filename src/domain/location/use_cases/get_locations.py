import logging
from typing import List

from src.infrastructure.database import database
from src.infrastructure.repositories import LocationRepository
from src.schemas.locations import LocationResponse

logger = logging.getLogger(__name__)


class GetLocationsUseCase:
    def __init__(self):
        self._database = database
        self._repo = LocationRepository()

    async def execute(self, skip: int = 0, limit: int = 10) -> List[LocationResponse]:
        with self._database.session() as session:
            locations = self._repo.get_all(session, skip, limit)
            return [LocationResponse.model_validate(location) for location in locations]