from typing import Optional
from pydantic import BaseModel, EmailStr, ConfigDict
from datetime import datetime
from uuid import UUID

class SchoolBase(BaseModel):
    name: str
    address: str
    latitude: str
    longitude: str
    start_time: str
    end_time: str

class SchoolCreate(SchoolBase):
    name: str
    address: str
    latitude: str
    longitude: str
    start_time: str
    end_time: str

class SchoolCreateResponse(SchoolBase):
    name: str
    address: str
    latitude: str
    longitude: str
    start_time: str
    end_time: str

class SchoolUpdate(BaseModel):
    name: Optional[str] = None
    address: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    start_time: Optional[str] = None
    end_time: Optional[str] = None

class School(SchoolBase):
    id: UUID
    is_active: bool
    created_at: datetime
    updated_at: Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)