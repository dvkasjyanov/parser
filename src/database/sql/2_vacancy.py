# Простой уровень :

# Вывести список активных вакансий (статус "открыта").
vacancy_status = """
select * from vacancy v 
where v.status = 'открыта'
"""

# Найти вакансии, где срок подачи заявок истёк.
vacancy_deadline = """
select * from vacancy v
where v.deadline < CURRENT_DATE
"""

# Отобразить вакансии по категориям (например, IT, HR, маркетинг).
vacancy_category = """
select * from vacancy v
where v.category = '%s'
"""

# ====================================================================================

# Средний уровень :

# Определить, сколько вакансий было закрыто в каждом месяце за последний год.
vacancy_statistics_on_close = """
with months as (
    select generate_series(
        date_trunc('month', CURRENT_DATE) - interval '11 months',  -- первый месяц годичного периода
        date_trunc('month', CURRENT_DATE),                         -- текущий месяц
        interval '1 month'
    )::date as month_start
)
select
    m.month_start,
    COUNT(v.id) AS closed_count
from months m
left join vacancy v
    on date_trunc('month', v.closed_at)::date = m.month_start
group by m.month_start
order by m.month_start
"""

# Найти вакансии, где количество кандидатов превышает 50.
vacancy_resume_count = """
with demanded_vacancy as (
	select 
		rtv.vacancy_id,
		COUNT(rtv.resume_id) as resume_count
	from resume_to_vacancy rtv 
	group by rtv.vacancy_id 
	having count(resume_id) > %s
)
select * from vacancy v 
join demanded_vacancy d on v.id = d.vacancy_id 
"""

# Показать вакансии с наивысшей зарплатой в каждой категории.
vacancy_max_salary = """
select v.category, MAX(v.salary) as max_salary from vacancy v 
group by v.category
"""

# ====================================================================================

# Высокий уровень :

# Сравнить заполненность вакансий по регионам (например, "Москва vs Санкт-Петербург").
compare_vacancy_completion = """
with vacancy_w_region as (
	select v.id, r."name"  from vacancy v
	join region r on r.id = v.region_id 
	where r."name" in (%s, %s)
)
select vwr."name", count(rtv.resume_id) from resume_to_vacancy rtv 
join vacancy_w_region vwr on rtv.vacancy_id = vwr.id
group by vwr."name" 
"""

# Определить, какие вакансии имеют наибольший средний срок закрытия (например, 30 дней).
vacancy_longest_period = """
select *, v.closed_at - v.opened_at as period from vacancy v
where v.opened_at is not null and v.closed_at is not null 
order by period desc
limit %s
"""