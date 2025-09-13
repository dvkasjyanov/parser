from typing import List, Optional
from pydantic import BaseModel


# === Модели запросов ===
    
class UpdateStageRequest(BaseModel):
    rtv_id: int
    stage: str

class UpdateVacancyStatusRequest(BaseModel):
    vacancy_id: int
    status: str

class AddVacancyRequest(BaseModel):
    name: str
    category: str
    salary: float
    region: str
    closed_at: str | None
    deadline: str
    skills: Optional[List[str]] = []

class AddSkillRequest(BaseModel):
    name: str

class AddRegionRequest(BaseModel):
    name: str
    avg_salary: int | None

class AutoreplyRequest(BaseModel):
    email: str
    msg: str


# === Модели ответов ===

class UpdateStageResponse(BaseModel):
    update_stage: str

class UpdateVacancyStatusResponse(BaseModel):
    update_vacancy_status: str

class AddVacancyResponse(BaseModel):
    add_vacancy: str

class AddSkillResponse(BaseModel):
    add_skill: str

class AddRegionResponse(BaseModel):
    add_region: str

class AutoreplyResponse(BaseModel):
    autoreply: str