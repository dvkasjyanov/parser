# Простой уровень :

# Проверить наличие дубликатов резюме (по email или номеру телефона).
duplications = """
select 'email' as dup_type, email as value, count(*) as cnt
from applicant
where email is not null
group by email
having count(*) > 1

union all

select 'phone' as dup_type, phone as value, count(*) as cnt
from applicant
where phone is not null
group by phone
having count(*) > 1;
"""

# Найти кандидатов с незаполненными полями (например, "Образование" или "Опыт").
null_field = """
select distinct a.id, a.full_name
from applicant a
left join resume r on r.applicant_id = a.id
left join education e on e.resume_id = r.id
left join experience x on x.resume_id = r.id
left join cv on cv.id = r.cv_id 
where 
       a.full_name is null
    or a.phone is null
    or a.email is null
    or a.birthday is null
    or a.region_id is null
    or r.vacancy is null
    or r.salary is null
    or r.cv_id is null
    or e.institution is null
    or e.major is null
    or e.level is null
    or e.start_year is null
    or e.end_year is null
    or x.company is null
    or x.position is null
    or x.start_date is null
    or x.end_date is null
    or x.category is null
    or cv."text" is null;
"""

# ====================================================================================

# Средний уровень :

# TODO: Переделать!
# Оптимизировать запрос на поиск кандидатов по нескольким критериям (использовать индексы).
index_w_criteria = """
select *
from cv
where text_tsv @@ plainto_tsquery('russian', %s)   -- полнотекстовый поиск (GIN индекс)
  and salary >= %s                                 -- числовой фильтр
  and created_at >= %s                             -- фильтр по дате
order by created_at desc                           -- сортировка по дате
limit %s;                                          -- топ-10
"""

# Проверить, что все вакансии имеют корректные даты (дата закрытия не раньше даты открытия).
bad_vacancies = """
select * from vacancy v
where v.closed_at < v.opened_at 
"""  # Выведет те вакансии, у которых даты некорректны. 

# ====================================================================================

# Высокий уровень :

# Реализовать запрос для автоматического архивирования старых резюме (например, неактивных более 6 месяцев).

# Построить запрос для синхронизации данных между таблицами (например, обновление статуса вакансии после найма кандидата).
