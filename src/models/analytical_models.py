from datetime import date, datetime, timedelta
from pydantic import BaseModel, Field


class Applicant(BaseModel):
    id: int
    full_name: str
    phone: str | None
    email: str | None
    birthday: date | None
    region_id: int

class Vacancy(BaseModel):
    id: int
    name: str
    status: str
    category: str
    salary: int
    opened_at: date
    closed_at: date | None
    deadline: date
    region_id: int

class Category_w_Seniority(BaseModel):
    a_id: int 
    a_full_name: str 
    v_category: str 
    v_seniority: str 
    r_id: int

class Resume(BaseModel):
    id: int
    vacancy: str
    salary: int | None
    additional_info: str
    applicant_id: int
    cv_id: int

class Applicant_w_City(BaseModel):
    id: int
    full_name: str
    phone: str
    email: str
    birthday: date | None
    region_id: int
    rr_name: str

class RequiredSkills(BaseModel):
    id: int
    full_name: str

class SeniorSalary(BaseModel):
    v_id: int
    v_vacancy: str 
    v_seniority: timedelta | None 
    v_salary: int | None 
    r_avg_salary: int

class Major_w_Graduation(BaseModel):
    a_id: int 
    a_full_name: str 
    e_institution: str | None 
    e_major: str | None 
    e_end_year: date | None

class Vacancy_Statistics_On_Close(BaseModel):
    m_month_start: date
    closed_count: int

class Vacancy_Max_Salary(BaseModel):
    category: str
    max_salary: int

class Compare_Vacancy_Completion(BaseModel):
    vwr_name: str 
    count: int

class Vacancy_Longest_Period(BaseModel):
    id: int
    name: str
    status: str
    category: str
    salary: int
    opened_at: date
    closed_at: date | None
    deadline: date
    region_id: int
    period: int

class MonthRecentInterview(BaseModel):
    a_id: int 
    a_full_name: str
    
class ResumeProgress(BaseModel):
    stage: str 
    stage_date: date

class HiringPeriod(BaseModel):
    avg_hiring_period: float

class StatisticsOnDenied(BaseModel):
    prev_stage: str
    rejected_cnt: int
    percent_of_all_rejections: float

class OldInterview(BaseModel):
    id: int
    full_name: str
    phone: str | None
    email: str | None
    birthday: date | None
    region_id: int
    stage_date: date

class Progress(BaseModel):
    id: int
    resume_to_vacancy_id: int
    stage: str
    stage_date: date

class TopVacancy(BaseModel):
    v_name: str 
    cnt: int

class CV(BaseModel):
    id: int
    text: str
    source: str | None
    text_tsv: str | None = Field(exclude=True)
    created_at: datetime

class TopRegion(BaseModel):
    r_name: str
    rc_total: int 

class Duplications(BaseModel):
    dup_type: str
    value: str 
    cnt: int

class NullField(BaseModel):
    id: int
    full_name: str

class New_CV(BaseModel):
    resumes_count: int

class Dynamics_of_Applies(BaseModel):
    month: date
    resumes_count: int

