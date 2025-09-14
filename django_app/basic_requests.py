# Базовые запросы, чтобы убедиться, что все работает
import requests

url = "http://localhost:8000/api/vacancy/"

data = {
    "vacancy": "Python Developer",
    "category": "IT",
    "salary": 150000,
    "status": "открыта",
    "region": "Москва",
    "opened_at": "2025-09-11",
    "closed_at": "2025-10-11",
    "deadline_date": "2025-10-01"
}

response = requests.post(url, json=data)

if response.status_code == 201:
    print("Вакансия успешно создана!")
    print(response.json())
else:
    print(f"Ошибка: {response.status_code}")
    print(response.json())

response = requests.get(url)


if response.status_code == 200:
    vacancies = response.json()
    print(vacancies)
else:
    print(f"Ошибка: {response.status_code}")
    

vacancy_id = 2
url = f"http://localhost:8000/api/vacancy/{vacancy_id}/"

data = {
    "salary": 200000
}

response = requests.patch(url, json=data)

if response.status_code == 200:
    updated_vacancy = response.json()
    print("Вакансия обновлена:")
    print("Название:", updated_vacancy["vacancy"])
    print("Новая зарплата:", updated_vacancy["salary"])
else:
    print(f"Ошибка: {response.status_code}")
    print(response.json())
    
vacancy_id = 2
url = f"http://localhost:8000/api/vacancy/{vacancy_id}/"

response = requests.delete(url)

if response.status_code == 204:
    print(f"Вакансия с id={vacancy_id} успешно удалена!")
else:
    print(f"Ошибка: {response.status_code}")
    print(response.json())


skill = "Python"
url = f"http://localhost:8000/api/cv/by_skill/?skill={skill}"

response = requests.get(url)

if response.status_code == 200:
    cvs = response.json()
    print(f"Найдено {len(cvs)} резюме с навыком {skill}:")
    for cv in cvs:
        print(f"CV ID: {cv['id']}, Applicant ID: {cv['applicant']}, Vacancy ID: {cv['vacancy']}")
else:
    print(f"Ошибка: {response.status_code}")
    print(response.json())
