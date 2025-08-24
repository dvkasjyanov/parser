from datetime import date
from pydantic import BaseModel, Field
from typing import Optional


class ExpirienceSchema(BaseModel):
    company: str = Field(alias="Компания")
    position: str = Field(alias="Компания")
    start_date: date = Field(alias="Дата начала")
    end_date: Optional[date] = Field(default=None, alias="Дата окончания")
