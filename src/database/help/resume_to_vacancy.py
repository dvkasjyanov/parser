from database.database import Database


rows = [
    {"resume_id": 1, "vacancy_id": 2},
    {"resume_id": 1, "vacancy_id": 4},
    {"resume_id": 1, "vacancy_id": 13},
    {"resume_id": 2, "vacancy_id": 1},
    {"resume_id": 2, "vacancy_id": 14},
    {"resume_id": 3, "vacancy_id": 2},
    {"resume_id": 3, "vacancy_id": 4},
    {"resume_id": 4, "vacancy_id": 3},
    {"resume_id": 4, "vacancy_id": 5},
    {"resume_id": 5, "vacancy_id": 4},
    {"resume_id": 6, "vacancy_id": 5},
    {"resume_id": 7, "vacancy_id": 6},
    {"resume_id": 8, "vacancy_id": 7},
    {"resume_id": 9, "vacancy_id": 1},
    {"resume_id": 10, "vacancy_id": 1},
    {"resume_id": 11, "vacancy_id": 1},
    {"resume_id": 12, "vacancy_id": 1},
    {"resume_id": 13, "vacancy_id": 1},
    {"resume_id": 13, "vacancy_id": 14},
    {"resume_id": 14, "vacancy_id": 1},
    {"resume_id": 15, "vacancy_id": 8},
    {"resume_id": 16, "vacancy_id": 1},
    {"resume_id": 17, "vacancy_id": 1},
    {"resume_id": 18, "vacancy_id": 1},
    {"resume_id": 18, "vacancy_id": 8},
    {"resume_id": 20, "vacancy_id": 1},
    {"resume_id": 21, "vacancy_id": 9},
    {"resume_id": 22, "vacancy_id": 1},
    {"resume_id": 23, "vacancy_id": 10},
    {"resume_id": 24, "vacancy_id": 1},
    {"resume_id": 24, "vacancy_id": 7},
    {"resume_id": 25, "vacancy_id": 6},
    {"resume_id": 26, "vacancy_id": 11},
    {"resume_id": 27, "vacancy_id": 12},
    {"resume_id": 28, "vacancy_id": 1},
    {"resume_id": 28, "vacancy_id": 14},
]

db = Database()

for row in rows:
    db.insert("resume_to_vacancy", row)

db.conn.commit()