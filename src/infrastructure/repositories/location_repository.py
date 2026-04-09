import logging
from sqlalchemy.orm import Session

from src.models import Location
from src.core.exceptions.database_exceptions import LocationNotFoundException

logger = logging.getLogger(__name__)


class LocationRepository:
    def __init__(self):
        self._model = Location

    def get_by_id(self, session: Session, location_id: int) -> Location:
        location = session.query(self._model).filter(self._model.id == location_id).first()
        if not location:
            raise LocationNotFoundException()
        return location

    def get_all(self, session: Session, skip: int = 0, limit: int = 10):
        return session.query(self._model).offset(skip).limit(limit).all()

    def create(self, session: Session, **kwargs) -> Location:
        location = self._model(**kwargs)
        session.add(location)
        session.flush()
        return location

    def update(self, session: Session, location: Location, **kwargs) -> Location:
        for key, value in kwargs.items():
            if value is not None:
                setattr(location, key, value)
        return location

    def delete(self, session: Session, location: Location) -> None:
        session.delete(location)