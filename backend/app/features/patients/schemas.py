from datetime import date, datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class PatientCreate(BaseModel):
    full_name: str = Field(min_length=2, max_length=200)
    birth_date: date | None = None
    phone: str | None = Field(default=None, max_length=40)
    notes: str | None = Field(default=None, max_length=4000)


class PatientUpdate(BaseModel):
    full_name: str | None = Field(default=None, min_length=2, max_length=200)
    birth_date: date | None = None
    phone: str | None = Field(default=None, max_length=40)
    notes: str | None = Field(default=None, max_length=4000)


class PatientRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: UUID
    display_id: int
    full_name: str
    birth_date: date | None
    phone: str | None
    notes: str | None
    active: bool
    created_at: datetime
    updated_at: datetime
