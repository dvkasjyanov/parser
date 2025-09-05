# Простой уровень :

# Вывести список кандидатов, прошедших интервью в текущем месяце.
month_recent_interview = """
select a.id, a.full_name from progress p
join resume_to_vacancy rtv on p.resume_to_vacancy_id = rtv.id
join resume r on r.id = rtv.resume_id
join applicant a on a.id = r.applicant_id
where p.stage = 'Интервью' and p.stage_date > CURRENT_DATE - interval '1 month'
"""

# Найти кандидатов, которые были отклонены на этапе собеседования.
rejected_resume_on_vacancy = """
select p1.resume_to_vacancy_id
from progress p1
where p1.stage = 'Интервью'
    and p1.resume_to_vacancy_id in (
        select p2.resume_to_vacancy_id
        from progress p2
        where p2.stage = 'Отказ'
    )
"""

# ====================================================================================

# Средний уровень :

# Показать путь кандидата через этапы (например, "Отклик → Тестовое задание → Интервью → Найм").
# Каждый кандидат может написать несколько резюме и подать их на разные вакансии.
# Ключ в данном случае - пара (resume_id, vacancy_id), т.е. id записи в resume_to_vacancy.
# Это скорее "путь резюме на данной вакансии", нежели "путь кандидата".
progress = """
select p.stage, p.stage_date from progress p 
where p.resume_to_vacancy_id = %s
"""

# Определить, сколько времени в среднем проходит от подачи заявки до найма.


# ====================================================================================

# Высокий уровень :

# Построить аналитику по отказам на каждом этапе (например, 30% кандидатов отсеивается на тестовом задании).
# TODO: ДОПИЛИТЬ ЗАПРОС
statistics_on_denied = """
with denied as (
	select p.resume_to_vacancy_id from progress p
	where p.stage = 'Отказ'
)
select p.resume_to_vacancy_id, count(*) - 1 as stage_number from progress p
where p.resume_to_vacancy_id in (select * from denied)
group by p.resume_to_vacancy_id
"""

# Выявить кандидатов, которые не проходили интервью более 6 месяцев (для пересмотра статуса).
old_interview = """
select * from progress p
where p.stage = 'Интервью'
	and CURRENT_DATE > p.stage_date + interval '6 months'
"""
