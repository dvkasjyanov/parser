import datetime

from database.database import Database

vacancies = [
    ["Маркетолог", "открыта", "Маркетинг", 90000, datetime.date(2025, 7, 20), None, datetime.date(2025, 9, 10), 2],
    ["Python-разработчик", "закрыта", "IT", 150000, datetime.date(2025, 6, 10), datetime.date(2025, 8, 25), datetime.date(2025, 7, 30), 15],
    ["HR-специалист", "открыта", "HR", 80000, datetime.date(2025, 8, 12), None, datetime.date(2025, 9, 30), 4],
    ["Веб-разработчик", "открыта", "IT", 120000, datetime.date(2025, 7, 15), None, datetime.date(2025, 9, 20), 12],
    ["HR-менеджер", "закрыта", "HR", 85000, datetime.date(2025, 5, 1), datetime.date(2025, 6, 15), datetime.date(2025, 5, 30), 8],
    ["Системный администратор", "открыта", "IT", 100000, datetime.date(2025, 8, 5), None, datetime.date(2025, 9, 25), 6],
    ["Менеджер по продажам", "открыта", "Маркетинг", 70000, datetime.date(2025, 7, 1), None, datetime.date(2025, 9, 5), 5],
    ["Контент-менеджер", "закрыта", "Маркетинг", 65000, datetime.date(2025, 4, 10), datetime.date(2025, 6, 1), datetime.date(2025, 5, 20), 7],
    ["Аналитик данных", "открыта", "IT", 140000, datetime.date(2025, 8, 18), None, datetime.date(2025, 9, 22), 1],
    ["Инженер-проектировщик", "закрыта", "Инженерия", 180000, datetime.date(2025, 3, 1), datetime.date(2025, 5, 10), datetime.date(2025, 4, 20), 11],
    ["Тестировщик ПО", "открыта", "IT", 110000, datetime.date(2025, 7, 28), None, datetime.date(2025, 9, 18), 10],
    ["UX/UI дизайнер", "закрыта", "IT", 130000, datetime.date(2025, 6, 5), datetime.date(2025, 8, 1), datetime.date(2025, 7, 15), 1],
    ["DevOps-инженер", "открыта", "IT", 160000, datetime.date(2025, 8, 10), None, datetime.date(2025, 9, 28), 2],
    ["Маркетолог (B2B-направление)", "открыта", "Маркетинг", 100000, datetime.date(2025, 8, 3), None, datetime.date(2025, 9, 17), 1],
]

keys = ["name", "status", "category", "salary", "opened_at", "closed_at", "deadline", "region_id"]

db = Database()

for vacancy in vacancies:
    record = dict(zip(keys, vacancy))
    db.insert("vacancy", record)

db.conn.commit()