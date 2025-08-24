from datetime import date, datetime
from pydantic import BaseModel, EmailStr, Field, field_validator
from typing import Optional


class ApplicantSchema(BaseModel):
    full_name: str = Field(min_length=1, alias="ФИО")
    phone: str = Field(alias="Телефон")
    email: EmailStr = Field(alias="Email")
    city: str = Field(alias="Город")
    birthday: Optional[date] = Field(default=None, alias="Дата рождения")

    @field_validator("birthday", mode="before")
    @classmethod
    def parse_birthday(cls, v):
        if not v:
            return None
        if isinstance(v, str):
            return datetime.strptime(v, "%d.%m.%Y").date()
        return v
