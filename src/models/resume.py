from pydantic import BaseModel, Field, field_validator
from typing import Optional


class ResumeSchema(BaseModel):
    vacancy: str = Field(alias="Вакансия")
    salary: Optional[str] = Field(default=None, alias="Зарплата")
    additional_info: str = Field(alias="Дополнительная информация")

    @field_validator("salary", mode="before")
    def empty_str_to_none(cls, v):
        return v or None
