from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import datetime


class LocationBase(BaseModel):
    name: str


class LocationCreate(LocationBase):
    pass


class LocationUpdate(BaseModel):
    name: Optional[str] = None
    is_published: Optional[bool] = None


class LocationResponse(LocationBase):
    id: int
    is_published: bool = True
    created_at: Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)