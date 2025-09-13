# Простой уровень :

# Вывести топ-5 самых популярных должностей (по количеству вакансий).
top_vacancy = """
select v.name, count(*) as cnt
from vacancy v 
group by v.name
order by cnt desc
limit 5
"""

# Определить, сколько новых резюме поступило за последнюю неделю.
new_cv = """
select COUNT(*) as resume_count from cv c 
where CURRENT_DATE < c.created_at + interval '1 week'
"""

# ====================================================================================

# Средний уровень :

# Построить динамику подачи резюме по месяцам.
dynamics_of_applies = """
select
    date_trunc('month', created_at) as month,
    count(*) as resumes_count
from cv
group by month
order by month;
"""

# Найти регион с наибольшим количеством кандидатов.
top_region = """
with region_count as (
	select a.region_id, count(a.id) as total
	from applicant a 
	group by a.region_id
)
select r."name", rc.total 
from region_count rc
join region r on r.id = rc.region_id 
order by rc.total desc
limit 1
"""

# ====================================================================================

# Высокий уровень :

# Определить, какие навыки наиболее востребованы в текущем сезоне (например, "Machine Learning", "React").

# Построить прогноз заполнения вакансий на основе исторических данных.
