from llm.llm_client import NeuralClient

from database.database import Database
from utils.config import Config


config = Config()
db = Database()

nn = NeuralClient(config)

db.cur.execute(
"""
SELECT rtv.id,
       cv.text AS cv_text,
       v.name AS vacancy_name,
       v.category AS vacancy_category,
       ARRAY_AGG(s.name) AS vacancy_skills
FROM resume_to_vacancy rtv
JOIN resume r ON r.id = rtv.resume_id
JOIN cv ON cv.id = r.cv_id
JOIN vacancy v ON v.id = rtv.vacancy_id
LEFT JOIN skill_to_vacancy stv ON stv.vacancy_id = v.id
LEFT JOIN skill s ON s.id = stv.skill_id
GROUP BY rtv.id, cv.text, v.name, v.category;
"""
)
rows = db.cur.fetchall()

for rtv_id, cv_text, vacancy_name, vacancy_category, vacancy_skills in rows:
    skills = [s for s in (vacancy_skills or []) if s is not None]
    vacancy_info = f"Вакансия: {vacancy_name}, категория: {vacancy_category}, навыки: {', '.join(vacancy_skills or [])}"
    try:
        score = nn.get_match_score(cv=cv_text, vacancy=vacancy_info)
        db.cur.execute("""
            INSERT INTO resume_to_vacancy_score (resume_to_vacancy_id, match_score)
            VALUES (%s, %s)
        """, (rtv_id, score))
        db.conn.commit()
        print(f"RTV {rtv_id} -> match_score={score}")
    except Exception as e:
        print(f"Ошибка для RTV {rtv_id}: {e}")