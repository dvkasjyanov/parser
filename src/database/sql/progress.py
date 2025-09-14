# Простой уровень :

# Вывести список кандидатов, прошедших интервью в текущем месяце.
month_recent_interview = """
select a.id, a.full_name from progress p
join resume_to_vacancy rtv on p.resume_to_vacancy_id = rtv.id
join resume r on r.id = rtv.resume_id
join applicant a on a.id = r.applicant_id
where p.stage = 'Интервью' and p.stage_date > CURRENT_DATE - interval '1 month'
"""

# TODO: Допилить!
# Найти кандидатов, которые были отклонены на этапе собеседования.
rejected_resume_on_vacancy = """
with rejected_applicant as (
	select p1.resume_to_vacancy_id
	from progress p1
	where p1.resume_to_vacancy_id in (
	    select p2.resume_to_vacancy_id
	    from progress p2
	    where p2.stage = 'Отказ'
	)
	group by p1.resume_to_vacancy_id
	having count(*) = 2
)
select a.*
from rejected_applicant ra
join resume_to_vacancy rtv on ra.resume_to_vacancy_id = rtv.id
join resume r on r.id = rtv.resume_id
join applicant a on a.id = r.applicant_id 
"""

# ====================================================================================

# Средний уровень :

# Каждый кандидат может написать несколько резюме и подать их на разные вакансии.
# Ключ в данном случае - пара (resume_id, vacancy_id), т.е. id записи в resume_to_vacancy.
# Это скорее "путь резюме на данной вакансии", нежели "путь кандидата".
# Показать путь кандидата через этапы (например, "Отклик → Тестовое задание → Интервью → Найм").
resume_progress = """
select p.stage, p.stage_date from progress p 
where p.resume_to_vacancy_id = %s
"""

# Определить, сколько времени в среднем проходит от подачи заявки до найма.
avg_hiring_period = """
with apply as (
    select resume_to_vacancy_id, stage_date as apply_date
    from progress
    where stage = 'Отклик'
),
hire as (
    select resume_to_vacancy_id, stage_date as hire_date
    from progress
    where stage = 'Найм'
)
select avg(h.hire_date - a.apply_date) as avg_days_to_hire
from apply a
join hire h using (resume_to_vacancy_id);
"""

# ====================================================================================

# Высокий уровень :

# Построить аналитику по отказам на каждом этапе (например, 30% кандидатов отсеивается на тестовом задании).
statistics_on_denied = """
with ordered as (
	select
    	resume_to_vacancy_id,
	    stage,
	    stage_date,
	    lag(stage) over (
	        partition by resume_to_vacancy_id
	        order by stage_date asc
	    ) as prev_stage
	  from progress
)
select
    prev_stage,
    count(*) as rejected_cnt,
    round(100.0 * count(*) / sum(count(*)) over (), 1) as percent_of_all_rejections
from ordered
where stage = 'Отказ'
group by prev_stage
order by rejected_cnt desc;
"""

# Выявить кандидатов, которые не проходили интервью более 6 месяцев (для пересмотра статуса).
old_interview = """
with old_interview as (
	select * from progress p
	where p.stage = 'Интервью'
		and CURRENT_DATE > p.stage_date + interval '6 months'
)
select a.*, oi.stage_date
from old_interview oi
join resume_to_vacancy rtv on oi.resume_to_vacancy_id = rtv.id
join resume r on r.id = rtv.resume_id
join applicant a on a.id = r.applicant_id 
"""
