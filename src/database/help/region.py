from database.database import Database


_region_list = [
    {"name": "Москва", "avg_salary": 113671},
    {"name": "Санкт-Петербург", "avg_salary": 80698},
    {"name": "Тюмень", "avg_salary": 100074},
    {"name": "Екатеринбург", "avg_salary": 112900},
    {"name": "Ростов-на-Дону", "avg_salary": 61883},
    {"name": "Воронеж", "avg_salary": 56381},
    {"name": "Краснодар", "avg_salary": 46861},
    {"name": "Самара", "avg_salary": 46176},
    {"name": "Пермь", "avg_salary": 50726},
    {"name": "Уфа", "avg_salary": 47524},
    {"name": "Челябинск", "avg_salary": 50034},
    {"name": "Новосибирск", "avg_salary": 50354},
    {"name": "Нижний Новгород", "avg_salary": 44030},
    {"name": "Калининград", "avg_salary": 45276},
    {"name": "Казань", "avg_salary": 65347},
    {"name": "Сочи", "avg_salary": 42057},
]

def get_region_id(region: str):
    """Функция для работы со справочником region.
    Не допускает дублирование записей."""

    db = Database()

    sql = "SELECT id FROM region WHERE name = %s"
    db.cur.execute(sql, (region))
    row = db.cur.fetchone()
    if row:
        return row[0]
    else:
        return None
    
db = Database()
for region in _region_list:
    db.insert("region", region)

db.conn.commit()


