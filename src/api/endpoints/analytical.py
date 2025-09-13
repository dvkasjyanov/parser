from datetime import date
from typing import Dict, Optional, List, Tuple

from fastapi import APIRouter, Request, Query

from database.sql import analytics, applicant, optimization, progress, vacancy
from database.database import Database
from models.analytical_models import *


applicant_router = APIRouter(tags=["Applicant"])
vacancy_router = APIRouter(tags=["Vacancy"])
progress_router = APIRouter(tags=["Progress"])
analytics_router = APIRouter(tags=["Analytics"])
optimization_router = APIRouter(tags=["Optimization"])

def execute_query(db: Database, query: str, params: Tuple[str] = ()):
    db.cur.execute(query, params)
    return db.cur.fetchall()

# ============================================================================================================================
# Applicant

# TODO: Проблема с годом
@applicant_router.get(
        "/applicant/category_w_seniority",
        summary="Поиск кандидатов по критериям",
        description="Возвращает кандидатов с опытом работы в определённой сфере (например, IT) и определённым стажем (например, 3 года)."
    )
def category_w_seniority(request: Request, category: str, years: int) -> Dict[str, List[Optional[Category_w_Seniority]]]:
    res = execute_query(request.app.state.db, applicant.category_w_seniority, params=(category, years))
    fields = Category_w_Seniority.model_fields 
    categories = [Category_w_Seniority(**dict(zip(fields, row))) for row in res]
    return {"category_w_seniority": categories}

@applicant_router.get(
        "/applicant/index_search",
        summary="Поиск резюме по термину",
        description='Возвращает резюме, где ключевые слова в описании совпадают с заданным термином (например, "Python").'
    )
def index_search(request: Request, keyword: str) -> Dict[str, List[Optional[Resume]]]:
    res = execute_query(request.app.state.db, applicant.index_search, params=(keyword,))
    fields = Resume.model_fields  
    resumes = [Resume(**dict(zip(fields, row))) for row in res]
    return {"index_search": resumes}

@applicant_router.get(
        "/applicant/applicant_w_city_required",
        summary="Поиск кандидатов по региону",
        description="Возвращает список кандидатов, зарегистрированных в определённом регионе (например, Москва)."
    )
def applicant_w_city_required(request: Request, city: str) -> Dict[str, List[Optional[Applicant_w_City]]]:
    res = execute_query(request.app.state.db, applicant.applicant_w_city_required, params=(city,))
    fields = Applicant_w_City.model_fields  
    applicants_w_cities = [Applicant_w_City(**dict(zip(fields, row))) for row in res]
    return {"applicant_w_city_required": applicants_w_cities}

# TODO: дадудада
@applicant_router.get(
        "/applicant/required_skills",
        summary="Поиск кандидатов по навыку",
        description="Возвращает кандидатов, обладающих всеми  из заданных навыков (например, Python, SQL, английский язык)."
    )
def required_skills(
    request: Request, 
    skills: List[str] = Query(..., description="Список навыков"), 
    count: int = Query(..., description="Количество навыков для совпадения")
) -> Dict[str, List[Optional[Applicant]]]:
    
    # Преобразуем список Python в кортеж для psycopg
    skills_tuple = tuple(skills)

    # Выполнение запроса
    res = execute_query(request.app.state.db, applicant.required_skills, params=(skills_tuple, count))

    # Преобразуем строки в Pydantic модели
    fields = Applicant.model_fields
    required_skills_list = [Applicant(**dict(zip(fields, row))) for row in res]

    return {"required_skills": required_skills_list}

@applicant_router.get(
        "/applicant/seniority_w_salary",
        summary="Фильтр резюме по стажу и ЗП",
        description="Возвращает резюме, где стаж работы в текущей компании превышает 2 года, и зарплата выше средней по региону."
    )
def seniority_w_salary(request: Request, years: int) -> Dict[str, List[Optional[SeniorSalary]]]:
    res = execute_query(request.app.state.db, applicant.seniority_w_salary, params=(years,))
    fields = SeniorSalary.model_fields  
    seniority_w_salary_list = [SeniorSalary(**dict(zip(fields, row))) for row in res]
    return {"seniority_w_salary": seniority_w_salary_list}

# TODO: Проблема с годом
@applicant_router.get(
      "/applicant/major_w_graduation",
        summary="Поиск кандидатов по образованию",
        description='Возвращает кандидатов, прошедших обучение по определённой программе (например, "Data Science") в течение последних 5 лет.'
    )
def major_w_graduation(request: Request, major: str, year: int) -> Dict[str, List[Optional[Major_w_Graduation]]]:
    res = execute_query(request.app.state.db, applicant.major_w_graduation, params=(major, year))
    fields = Major_w_Graduation.model_fields  
    major_w_graduation_list = [Major_w_Graduation(**dict(zip(fields, row))) for row in res]
    return {"major_w_graduation": major_w_graduation_list}

# ============================================================================================================================
# Vacancy

@vacancy_router.get(
        "/vacancy/vacancy_status",
        summary="Активные вакансии",
        description='Возвращает список активных вакансий (статус "открыта").'
    )
def vacancy_status(request: Request) -> Dict[str, List[Vacancy]]:
    res = execute_query(request.app.state.db, vacancy.vacancy_status)
    fields = Vacancy.model_fields  
    vacancies = [Vacancy(**dict(zip(fields, row))) for row in res]
    return {"vacancy_status": vacancies}

@vacancy_router.get(
        "/vacancy/vacancy_deadline",
        summary="Вакансии с закрытой подачей заявок",
        description="Возвращает вакансии, где срок подачи заявок истёк."
    )
def vacancy_deadline(request: Request) -> Dict[str, List[Vacancy]]:
    res = execute_query(request.app.state.db, vacancy.vacancy_deadline)
    fields = Vacancy.model_fields  
    vacancies = [Vacancy(**dict(zip(fields, row))) for row in res]
    return {"vacancy_deadline": vacancies}

@vacancy_router.get(
        "/vacancy/vacancy_category",
        summary="Поиск вакансий по категории",
        description="Возвращает вакансии по категориям (например, IT, HR, маркетинг)."
    )
def vacancy_category(request: Request, category: str) -> Dict[str, List[Vacancy]]:
    res = execute_query(request.app.state.db, vacancy.vacancy_category, params=(category,))
    fields = Vacancy.model_fields  
    vacancies = [Vacancy(**dict(zip(fields, row))) for row in res]
    return {"vacancy_category": vacancies}

@vacancy_router.get(
        "/vacancy/vacancy_statistics_on_close",
        summary="Статистика закрытых вакансий",
        description="Показывает, сколько вакансий было закрыто в каждом месяце за последний год."
    )
def vacancy_statistics_on_close(request: Request) -> Dict[str, List[Vacancy_Statistics_On_Close]]:
    res = execute_query(request.app.state.db, vacancy.vacancy_statistics_on_close)
    fields = Vacancy_Statistics_On_Close.model_fields  
    vacancies = [Vacancy_Statistics_On_Close(**dict(zip(fields, row))) for row in res]
    return {"vacancy_statistics_on_close": vacancies}

@vacancy_router.get(
        "/vacancy/vacancy_resume_count",
        summary="Вакансии по числу заявок",
        description="Возвращает вакансии, где количество кандидатов превышает определённое количество."
    )
def vacancy_resume_count(request: Request, count: int) -> Dict[str, List[Vacancy]]:
    res = execute_query(request.app.state.db, vacancy.vacancy_resume_count, params=(count,))
    fields = Vacancy.model_fields  
    vacancies = [Vacancy(**dict(zip(fields, row))) for row in res]
    return {"vacancy_resume_count": vacancies}

@vacancy_router.get(
       "/vacancy/vacancy_max_salary",
        summary="Максимальные зарплаты по категориям",
        description="Возвращает вакансии с наивысшей зарплатой в каждой категории."
    )
def vacancy_max_salary(request: Request) -> Dict[str, List[Vacancy_Max_Salary]]:
    res = execute_query(request.app.state.db, vacancy.vacancy_max_salary)
    fields = Vacancy_Max_Salary.model_fields  
    vacancies = [Vacancy_Max_Salary(**dict(zip(fields, row))) for row in res]
    return {"vacancy_max_salary": vacancies}

@vacancy_router.get(
       "/vacancy/compare_vacancy_completion",
        summary="Сравнение заполненности регионов",
        description='Сравнивает заполненность вакансий по регионам (например, "Москва vs Санкт-Петербург").'
    )
def compare_vacancy_completion(request: Request, region_1: str, region_2: str) -> Dict[str, List[Compare_Vacancy_Completion]]:
    res = execute_query(request.app.state.db, vacancy.compare_vacancy_completion, params=(region_1, region_2))
    fields = Compare_Vacancy_Completion.model_fields  
    vacancies = [Compare_Vacancy_Completion(**dict(zip(fields, row))) for row in res]
    return {"compare_vacancy_completion": vacancies}

@vacancy_router.get(
       "/vacancy/vacancy_longest_period",
        summary="",
        description="Возвращает вакансии с наибольшим средним сроком закрытия (например, 30 дней)."
    )
def vacancy_longest_period(request: Request, limit: int) -> Dict[str, List[Vacancy_Longest_Period]]:
    res = execute_query(request.app.state.db, vacancy.vacancy_longest_period, params=(limit,))
    fields = Vacancy_Longest_Period.model_fields  
    vacancies = [Vacancy_Longest_Period(**dict(zip(fields, row))) for row in res]
    return {"vacancy_longest_period": vacancies}

# ============================================================================================================================
# Progress

@progress_router.get(
       "/progress/month_recent_interview",
        summary="Интервью в текущем месяце",
        description="Возвращает список кандидатов, прошедших интервью в текущем месяце."
    )
def month_recent_interview(request: Request) -> Dict[str, List[MonthRecentInterview]]:
    res = execute_query(request.app.state.db, progress.month_recent_interview)
    fields = MonthRecentInterview.model_fields  
    interviews = [MonthRecentInterview(**dict(zip(fields, row))) for row in res]
    return {"month_recent_interview": interviews}

@progress_router.get(
       "/progress/rejected_resume_on_vacancy",
        summary="Кандидаты с отказом на собеседовании",
        description="Возвращает кандидатов, которые были отклонены на этапе собеседования."
    )
def rejected_resume_on_vacancy(request: Request) -> Dict[str, List[Applicant]]:
    res = execute_query(request.app.state.db, progress.rejected_resume_on_vacancy)
    fields = Applicant.model_fields  
    interviews = [Applicant(**dict(zip(fields, row))) for row in res]
    return {"rejected_resume_on_vacancy": interviews}

@progress_router.get(
       "/progress/resume_progress",
        summary="Путь кандидата",
        description='Возвращает путь кандидата через этапы ("Отклик → Тестовое задание → Интервью → Найм").'
    )
def resume_progress(request: Request, resume_id: int) -> Dict[str, List[ResumeProgress]]:
    res = execute_query(request.app.state.db, progress.resume_progress, params=(resume_id,))
    fields = ResumeProgress.model_fields  
    stages = [ResumeProgress(**dict(zip(fields, row))) for row in res]
    return {"resume_progress": stages}

@progress_router.get(
       "/progress/avg_hiring_period",
        summary="Среднее время от заявки до найма",
        description="Возвращает среднее время от подачи заявки до найма."
    )
def avg_hiring_period(request: Request) -> Dict[str, List[HiringPeriod]]:
    res = execute_query(request.app.state.db, progress.avg_hiring_period)
    fields = HiringPeriod.model_fields  
    period = [HiringPeriod(**dict(zip(fields, row))) for row in res]
    return {"avg_hiring_period": period}

@progress_router.get(
       "/progress/statistics_on_denied",
        summary="Аналитика по отказам",
        description="Возвращает аналитику по отказам на каждом этапе (например, 30% кандидатов отсеивается на тестовом задании)."
    )
def statistics_on_denied(request: Request) -> Dict[str, List[StatisticsOnDenied]]:
    res = execute_query(request.app.state.db, progress.statistics_on_denied)
    fields = StatisticsOnDenied.model_fields  
    statistics = [StatisticsOnDenied(**dict(zip(fields, row))) for row in res]
    return {"statistics_on_denied": statistics}

@progress_router.get(
       "/progress/old_interview",
        summary="Неактивные кандидаты",
        description="Возвращает кандидатов, которые не проходили интервью более 6 месяцев."
    )
def old_interview(request: Request) -> Dict[str, List[OldInterview]]:
    res = execute_query(request.app.state.db, progress.old_interview)
    fields = OldInterview.model_fields  
    counts = [OldInterview(**dict(zip(fields, row))) for row in res]
    return {"old_interview": counts}

# ============================================================================================================================
# Analytics

@analytics_router.get(
       "/analytics/top_vacancy",
        summary="Топ-5 самых популярных должностей",
        description="Топ-5 самых популярных должностей (по количеству вакансий)."
    )
def top_vacancy(request: Request) -> Dict[str, List[TopVacancy]]:
    res = execute_query(request.app.state.db, analytics.top_vacancy)
    fields = TopVacancy.model_fields  
    olds = [TopVacancy(**dict(zip(fields, row))) for row in res]
    return {"top_vacancy": olds}

@analytics_router.get(
       "/analytics/new_cv",
        summary="Новые резюме недели",
        description="Количество новых резюме за последнюю неделю."
    )
def new_cv(request: Request) -> Dict[str, List[New_CV]]:
    res = execute_query(request.app.state.db, analytics.new_cv)
    fields = New_CV.model_fields  
    cvs = [New_CV(**dict(zip(fields, row))) for row in res]
    return {"new_cv": cvs}

@analytics_router.get(
       "/analytics/dynamics_of_applies",
        summary="Динамика подачи резюме",
        description="Показывает динамику подачи резюме по месяцам."
    )
def dynamics_of_applies(request: Request) -> Dict[str, List[Dynamics_of_Applies]]:
    res = execute_query(request.app.state.db, analytics.dynamics_of_applies)
    fields = Dynamics_of_Applies.model_fields  
    applies = [Dynamics_of_Applies(**dict(zip(fields, row))) for row in res]
    return {"dynamics_of_applies": applies}

@analytics_router.get(
       "/analytics/top_region",
        summary="Регион с наибольшим количеством кандидатов",
        description="Возвращает регион с наибольшим количеством кандидатов."
    )
def top_region(request: Request) -> Dict[str, List[TopRegion]]:
    res = execute_query(request.app.state.db, analytics.top_region)
    fields = TopRegion.model_fields  
    region = [TopRegion(**dict(zip(fields, row))) for row in res]
    return {"top_region": region}

# ============================================================================================================================
# Optimization

@optimization_router.get(
        "/optimization/duplications",
        summary="Дубликаты резюме",
        description="Возвращает дубликаты резюме (по email или номеру телефона)."
    )
def duplications(request: Request) -> Dict[str, List[Duplications]]:
    res = execute_query(request.app.state.db, optimization.duplications)
    fields = Duplications.model_fields  
    duplications = [Duplications(**dict(zip(fields, row))) for row in res]
    return {"duplications": duplications}

@optimization_router.get(
        "/optimization/null_field",
        summary="Кандидаты с незаполненными полями",
        description='Возвращает кандидатов с незаполненными полями (например, "Образование" или "Опыт").'
    )
def null_field(request: Request) -> Dict[str, List[NullField]]:
    res = execute_query(request.app.state.db, optimization.null_field)
    fields = NullField.model_fields  
    applicants = [NullField(**dict(zip(fields, row))) for row in res]
    return {"null_field": applicants}

@optimization_router.get(
        "/optimization/index_w_criteria",
        summary="Оптимизированный запрос",
        description="Оптимизированный запрос на поиск кандидатов по нескольким критериям."
    )
def index_w_criteria(request: Request, keyword: str, salary: int, created_at: date, limit: int) -> Dict[str, List[CV]]:
    res = execute_query(request.app.state.db, optimization.index_w_criteria, params=(keyword, salary, created_at, limit))
    fields = CV.model_fields  
    vacancies = [CV(**dict(zip(fields, row))) for row in res]
    return {"index_w_criteria": vacancies}

@optimization_router.get(
        "/optimization/bad_vacancies",
        summary="Проверка корректности дат",
        description="Проверяет вакансии на корректные даты (дата закрытия не раньше даты открытия)."
    )
def bad_vacancies(request: Request) -> Dict[str, List[Vacancy]]:
    res = execute_query(request.app.state.db, optimization.bad_vacancies)
    fields = Vacancy.model_fields  
    vacancies = [Vacancy(**dict(zip(fields, row))) for row in res]
    return {"bad_vacancies": vacancies}
