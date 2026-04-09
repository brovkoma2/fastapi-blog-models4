from pydantic import BaseModel, ConfigDict, Field, EmailStr, field_validator
from typing import Optional
import re


class UserBase(BaseModel):
    login: str = Field(..., alias='username')
    email: EmailStr


class UserCreate(UserBase):
    password: str

    @field_validator('login')
    @classmethod
    def validate_login(cls, v: str) -> str:
        if len(v) < 3:
            raise ValueError('Login must be at least 3 characters long')
        if len(v) > 150:
            raise ValueError('Login must be at most 150 characters long')
        if not re.match(r'^[a-zA-Z0-9_]+$', v):
            raise ValueError('Login can only contain letters, numbers and underscores')
        return v

    @field_validator('password')
    @classmethod
    def validate_password(cls, v: str) -> str:
        if len(v) < 6:
            raise ValueError('Password must be at least 6 characters long')
        if len(v) > 128:
            raise ValueError('Password must be at most 128 characters long')
        return v


class UserUpdate(BaseModel):
    login: Optional[str] = None
    email: Optional[EmailStr] = None
    password: Optional[str] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    is_active: Optional[bool] = None

    @field_validator('login')
    @classmethod
    def validate_login(cls, v: Optional[str]) -> Optional[str]:
        if v is not None:
            if len(v) < 3:
                raise ValueError('Login must be at least 3 characters long')
            if len(v) > 150:
                raise ValueError('Login must be at most 150 characters long')
            if not re.match(r'^[a-zA-Z0-9_]+$', v):
                raise ValueError('Login can only contain letters, numbers and underscores')
        return v


class UserResponse(UserBase):
    id: int
    is_active: bool = True
    first_name: str = ""
    last_name: str = ""

    model_config = ConfigDict(from_attributes=True, populate_by_name=True)