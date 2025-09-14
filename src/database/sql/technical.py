new_stage = """
INSERT INTO progress (resume_to_vacancy_id, stage, stage_date)
VALUES (%s, %s, CURRENT_DATE)
"""

update_vacancy_status = """
UPDATE vacancy
SET status = %s
WHERE id = %s
"""

add_vacancy = """
WITH ins AS (
    INSERT INTO region (name)
    VALUES (%s)
    ON CONFLICT (name) DO UPDATE SET name = EXCLUDED.name
    RETURNING id
)
INSERT INTO vacancy (name, status, category, salary, opened_at, closed_at, deadline_date, region_id)
VALUES (
    %s,                    -- vacancy.name
    'открыта',             -- vacancy.status
    %s,                    -- vacancy.category
    %s,                    -- vacancy.salary
    CURRENT_DATE,          -- opened_at
    %s,                    -- closed_at
    %s,                    -- deadline_date
    (SELECT id FROM ins)   -- либо новый id, либо существующий
)
RETURNING id;
"""

skill_id = """
SELECT id
FROM skill
WHERE name = %s
"""

add_skill_to_vacancy = """
INSERT INTO skill_to_vacancy (skill_id, vacancy_id)
VALUES (%s, %s)
RETURNING id
"""

add_skill = """
WITH ins AS (
    INSERT INTO skill (name)
    VALUES (%s)
    ON CONFLICT (name) DO UPDATE SET name = EXCLUDED.name
    RETURNING id
)
SELECT id FROM ins
UNION
SELECT id FROM skill WHERE name = %s;
"""

add_region = """
WITH ins AS (
    INSERT INTO region (name, avg_salary)
    VALUES (%s, %s)
    ON CONFLICT (name) DO UPDATE SET avg_salary = EXCLUDED.avg_salary
    RETURNING id
)
SELECT id FROM ins
UNION
SELECT id FROM region WHERE name = %s;
"""