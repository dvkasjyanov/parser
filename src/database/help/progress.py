from datetime import date
from database.database import Database


progress_rows = [
    {'resume_to_vacancy_id': 1, 'stage': 'Отклик', 'stage_date': date(2025, 1, 2)},
    {'resume_to_vacancy_id': 1, 'stage': 'Тестовое задание', 'stage_date': date(2025, 1, 5)},
    {'resume_to_vacancy_id': 1, 'stage': 'Интервью', 'stage_date': date(2025, 1, 10)},
    
    {'resume_to_vacancy_id': 2, 'stage': 'Отклик', 'stage_date': date(2025, 1, 3)},
    {'resume_to_vacancy_id': 2, 'stage': 'Тестовое задание', 'stage_date': date(2025, 1, 7)},
    
    {'resume_to_vacancy_id': 3, 'stage': 'Отклик', 'stage_date': date(2025, 1, 4)},
    {'resume_to_vacancy_id': 3, 'stage': 'Тестовое задание', 'stage_date': date(2025, 1, 8)},
    {'resume_to_vacancy_id': 3, 'stage': 'Интервью', 'stage_date': date(2025, 1, 12)},
    
    {'resume_to_vacancy_id': 4, 'stage': 'Отклик', 'stage_date': date(2025, 1, 5)},
    {'resume_to_vacancy_id': 4, 'stage': 'Отказ', 'stage_date': date(2025, 1, 9)},
    
    {'resume_to_vacancy_id': 5, 'stage': 'Отклик', 'stage_date': date(2025, 1, 6)},
    {'resume_to_vacancy_id': 5, 'stage': 'Тестовое задание', 'stage_date': date(2025, 1, 10)},
    
    {'resume_to_vacancy_id': 6, 'stage': 'Отклик', 'stage_date': date(2025, 1, 7)},
    {'resume_to_vacancy_id': 6, 'stage': 'Тестовое задание', 'stage_date': date(2025, 1, 11)},
    {'resume_to_vacancy_id': 6, 'stage': 'Интервью', 'stage_date': date(2025, 1, 16)},
    {'resume_to_vacancy_id': 6, 'stage': 'Найм', 'stage_date': date(2025, 1, 21)},
    
    {'resume_to_vacancy_id': 7, 'stage': 'Отклик', 'stage_date': date(2025, 1, 8)},
    {'resume_to_vacancy_id': 7, 'stage': 'Тестовое задание', 'stage_date': date(2025, 1, 12)},
    
    {'resume_to_vacancy_id': 8, 'stage': 'Отклик', 'stage_date': date(2025, 1, 9)},
    {'resume_to_vacancy_id': 8, 'stage': 'Тестовое задание', 'stage_date': date(2025, 1, 14)},
    
    {'resume_to_vacancy_id': 9, 'stage': 'Отклик', 'stage_date': date(2025, 1, 10)},
    {'resume_to_vacancy_id': 9, 'stage': 'Тестовое задание', 'stage_date': date(2025, 1, 14)},
    {'resume_to_vacancy_id': 9, 'stage': 'Интервью', 'stage_date': date(2025, 1, 18)},
    
    {'resume_to_vacancy_id': 10, 'stage': 'Отклик', 'stage_date': date(2025, 1, 11)},
    {'resume_to_vacancy_id': 10, 'stage': 'Отказ', 'stage_date': date(2025, 1, 15)},
    
    {'resume_to_vacancy_id': 11, 'stage': 'Отклик', 'stage_date': date(2025, 1, 12)},
    {'resume_to_vacancy_id': 11, 'stage': 'Тестовое задание', 'stage_date': date(2025, 1, 16)},
    
    {'resume_to_vacancy_id': 12, 'stage': 'Отклик', 'stage_date': date(2025, 1, 13)},
    {'resume_to_vacancy_id': 12, 'stage': 'Интервью', 'stage_date': date(2025, 1, 18)},
    
    {'resume_to_vacancy_id': 13, 'stage': 'Отклик', 'stage_date': date(2025, 1, 14)},
    {'resume_to_vacancy_id': 13, 'stage': 'Тестовое задание', 'stage_date': date(2025, 1, 18)},
    
    {'resume_to_vacancy_id': 14, 'stage': 'Отклик', 'stage_date': date(2025, 1, 15)},
    {'resume_to_vacancy_id': 14, 'stage': 'Тестовое задание', 'stage_date': date(2025, 1, 19)},
    
    {'resume_to_vacancy_id': 15, 'stage': 'Отклик', 'stage_date': date(2025, 1, 16)},
    {'resume_to_vacancy_id': 15, 'stage': 'Интервью', 'stage_date': date(2025, 1, 21)},
    
    {'resume_to_vacancy_id': 16, 'stage': 'Отклик', 'stage_date': date(2025, 1, 17)},
    {'resume_to_vacancy_id': 16, 'stage': 'Отказ', 'stage_date': date(2025, 1, 21)},
    
    {'resume_to_vacancy_id': 17, 'stage': 'Отклик', 'stage_date': date(2025, 1, 18)},
    {'resume_to_vacancy_id': 17, 'stage': 'Тестовое задание', 'stage_date': date(2025, 1, 22)},
    
    {'resume_to_vacancy_id': 18, 'stage': 'Отклик', 'stage_date': date(2025, 1, 19)},
    {'resume_to_vacancy_id': 18, 'stage': 'Тестовое задание', 'stage_date': date(2025, 1, 23)},
    {'resume_to_vacancy_id': 18, 'stage': 'Отказ', 'stage_date': date(2025, 1, 27)},
    
    {'resume_to_vacancy_id': 20, 'stage': 'Отклик', 'stage_date': date(2025, 1, 20)},
    {'resume_to_vacancy_id': 20, 'stage': 'Тестовое задание', 'stage_date': date(2025, 1, 24)},
    
    {'resume_to_vacancy_id': 21, 'stage': 'Отклик', 'stage_date': date(2025, 1, 21)},
    {'resume_to_vacancy_id': 21, 'stage': 'Интервью', 'stage_date': date(2025, 1, 26)},
    
    {'resume_to_vacancy_id': 22, 'stage': 'Отклик', 'stage_date': date(2025, 1, 22)},
    {'resume_to_vacancy_id': 22, 'stage': 'Тестовое задание', 'stage_date': date(2025, 1, 26)},
    
    {'resume_to_vacancy_id': 23, 'stage': 'Отклик', 'stage_date': date(2025, 1, 23)},
    {'resume_to_vacancy_id': 23, 'stage': 'Отказ', 'stage_date': date(2025, 1, 27)},
    
    {'resume_to_vacancy_id': 24, 'stage': 'Отклик', 'stage_date': date(2025, 1, 24)},
    {'resume_to_vacancy_id': 24, 'stage': 'Тестовое задание', 'stage_date': date(2025, 1, 28)},
    
    {'resume_to_vacancy_id': 25, 'stage': 'Отклик', 'stage_date': date(2025, 1, 25)},
    {'resume_to_vacancy_id': 25, 'stage': 'Найм', 'stage_date': date(2025, 1, 30)},
    
    {'resume_to_vacancy_id': 26, 'stage': 'Отклик', 'stage_date': date(2025, 1, 26)},
    {'resume_to_vacancy_id': 26, 'stage': 'Тестовое задание', 'stage_date': date(2025, 1, 30)},
    
    {'resume_to_vacancy_id': 27, 'stage': 'Отклик', 'stage_date': date(2025, 1, 27)},
    {'resume_to_vacancy_id': 27, 'stage': 'Интервью', 'stage_date': date(2025, 2, 1)},
    
    {'resume_to_vacancy_id': 28, 'stage': 'Отклик', 'stage_date': date(2025, 1, 28)},
    {'resume_to_vacancy_id': 28, 'stage': 'Тестовое задание', 'stage_date': date(2025, 2, 2)},
    {'resume_to_vacancy_id': 28, 'stage': 'Найм', 'stage_date': date(2025, 2, 7)},

    {'resume_to_vacancy_id': 29, 'stage': 'Отклик', 'stage_date': date(2025, 1, 20)},
    {'resume_to_vacancy_id': 29, 'stage': 'Тестовое задание', 'stage_date': date(2025, 1, 24)},
    
    {'resume_to_vacancy_id': 30, 'stage': 'Отклик', 'stage_date': date(2025, 1, 21)},
    {'resume_to_vacancy_id': 30, 'stage': 'Интервью', 'stage_date': date(2025, 1, 26)},
    
    {'resume_to_vacancy_id': 31, 'stage': 'Отклик', 'stage_date': date(2025, 1, 22)},
    
    {'resume_to_vacancy_id': 32, 'stage': 'Отклик', 'stage_date': date(2025, 1, 23)},
    {'resume_to_vacancy_id': 32, 'stage': 'Отказ', 'stage_date': date(2025, 1, 27)},

    {'resume_to_vacancy_id': 33, 'stage': 'Отклик', 'stage_date': date(2025, 1, 20)},
    {'resume_to_vacancy_id': 33, 'stage': 'Тестовое задание', 'stage_date': date(2025, 1, 24)},
    
    {'resume_to_vacancy_id': 34, 'stage': 'Отклик', 'stage_date': date(2025, 1, 21)},
    
    {'resume_to_vacancy_id': 35, 'stage': 'Отклик', 'stage_date': date(2025, 1, 22)},
    {'resume_to_vacancy_id': 35, 'stage': 'Тестовое задание', 'stage_date': date(2025, 1, 26)},
    
    {'resume_to_vacancy_id': 36, 'stage': 'Отклик', 'stage_date': date(2025, 1, 23)},
    {'resume_to_vacancy_id': 36, 'stage': 'Отказ', 'stage_date': date(2025, 1, 27)},
]

db = Database()
for progress in progress_rows:
    db.insert("progress", progress)

db.conn.commit()