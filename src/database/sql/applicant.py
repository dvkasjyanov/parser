# Простой уровень :

# Найти кандидатов с опытом работы в определённой сфере (например, IT) и минимальным стажем (например, 3 года).
category_w_seniority = """
with valid_experience as (
	select *, AGE(coalesce(e.end_date, CURRENT_DATE), e.start_date) as seniority from experience e 
	where e.category = %s
		and AGE(coalesce(e.end_date, CURRENT_DATE), e.start_date) > '%s years'
)
select a.id, a.full_name, v.category, v.seniority, r.id as r_id
from applicant a 
join resume r on r.applicant_id = a.id
join valid_experience v on v.resume_id = r.id
"""

# Вывести резюме, где ключевые слова в описании совпадают с заданным термином (например, "Python").
index_search = """
select r.*
from cv
join resume r on r.cv_id = cv.id
where text_tsv @@ plainto_tsquery('russian', %s);
"""

# Показать список кандидатов, зарегистрированных в определённом регионе (например, Москва).
applicant_w_city_required = """
with region_required as (
	select r.id, r.name
	from region r 
	where r.name = %s
)
select a.*, rr."name" from applicant a 
join region_required rr on a.region_id = rr.id
"""

# ====================================================================================

# Средний уровень :

# Найти кандидатов, обладающих всеми  из заданных навыков (например, Python, SQL, английский язык).
required_skills = """
select a.*
from resume_to_skill rts
join skill s on rts.skill_id = s.id
join resume r on r.id = rts.resume_id
join applicant a on a.id = r.applicant_id
where s.name = ANY(%s)
group by a.id, a.full_name, a.phone, a.email, a.birthday, a.region_id
having COUNT(DISTINCT s.id) = %s
"""

# Отфильтровать резюме, где стаж работы в текущей компании превышает 2 года, и зарплата выше средней по региону.
seniority_w_salary = """
with experience_data as(
	select 
		res.id, res.vacancy, res.salary, res.applicant_id, 
		AGE(coalesce(e.end_date, CURRENT_DATE), e.start_date) as seniority
	from resume res 
	join experience e on res.id = e.resume_id
	join applicant a on res.applicant_id = a.id
),
valid_seniority as (
	select *
	from experience_data
	where seniority > '%s years'
)
select v.id, v.vacancy, v.seniority, v.salary, r.avg_salary
from valid_seniority v
join applicant a on v.applicant_id = a.id
join region r on a.region_id = r.id
where v.salary > r.avg_salary;
"""

# Поиск кандидатов, прошедших обучение по определённой программе (например, "Data Science") в течение последних 5 лет.

major_w_graduation = """
select a.id, a.full_name, e.institution, e.major, e.end_year from education e
join resume r on e.resume_id = r.id
join applicant a on a.id = r.applicant_id
where major = %s 
	and e.end_year >= CURRENT_DATE - interval '%s years'
"""

# ====================================================================================

# Высокий уровень :

# Построить рекомендательный запрос: найти кандидатов, похожих на успешного сотрудника (сравнивая навыки, опыт, регион).

# Определить кандидатов, которые соответствуют требованиям вакансии (например, "Java разработчик с опытом Spring Boot и знанием DevOps").
