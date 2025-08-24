from datetime import date
from pydantic import BaseModel, Field
from typing import Optional


class EducationSchema(BaseModel):
    institution: str
    major: Optional[str] = Field(default=None)
    level: Optional[str]
    start_year: int
    end_year: Optional[int] = Field(default=None)
