import pytest

from fastapi.testclient import TestClient
from src.api.server.fast import app


@pytest.fixture
def client():
    with TestClient(app) as c:
        yield c

def test_applicant(client):

    data = client.get("/applicant/index_search?keyword=Python").json()
    assert data["index_search"] == [{'id': 1, 'vacancy': 'UPPER-MIDDLE / TL Python Developer', 'salary': 250000, 'additional_info': 'Опытный Python-разработчик и тимлид с более чем 3-летним опытом в разработке и \nпроектировании высоконагруженных систем. Эксперт в микросервисной архитектуре, \nинтеграциях и построении команд. Умею работать с легаси-кодом, внедрять современные \nподходы и инструменты, проводить код-ревью и собеседования. Готов к командировкам. Готов к командировкам \n \nАнглийский язык — технический \n \nВодительские права категории B', 'applicant_id': 1, 'cv_id': 1}, {'id': 3, 'vacancy': 'Python-разработчик', 'salary': None, 'additional_info': 'Обожаю писать чистый код, разбираться в сложных задачах и развивать backend-\nсервисы.', 'applicant_id': 3, 'cv_id': 3}, {'id': 19, 'vacancy': 'DevOps-инженер', 'salary': None, 'additional_info': 'Люблю автоматизировать процессы и делать системы надёжными. Работаю в команде и нахожу нестандартные решения.', 'applicant_id': 19, 'cv_id': 19}, {'id': 21, 'vacancy': 'Аналитик данных', 'salary': None, 'additional_info': 'Люблю работать с данными и извлекать из них полезные инсайты. Быстро обучаюсь и умею видеть детали.', 'applicant_id': 21, 'cv_id': 21}, {'id': 22, 'vacancy': 'Маркетолог', 'salary': 90000, 'additional_info': 'Стратегический маркетолог с фокусом на data-driven решениях. Опыт в управлении командой 3 года. К командировкам не готова.', 'applicant_id': 22, 'cv_id': 22}]

    data = client.get("/applicant/applicant_w_city_required?city=Москва").json()
    assert data["applicant_w_city_required"] == [{'id': 1, 'full_name': 'Сергеев Даниил Александрович', 'phone': '+7 (999) 123-45-67', 'email': 'daniil.sergeev@email.com', 'birthday': '1991-08-14', 'region_id': 1, 'rr_name': 'Москва'}, {'id': 5, 'full_name': 'Алексей Смирнов', 'phone': '+7 (999) 123-45-67', 'email': 'alexey.smirnov@example.com', 'birthday': None, 'region_id': 1, 'rr_name': 'Москва'}, {'id': 8, 'full_name': 'Иванов Иван Иванович', 'phone': '+7 (900) 123-45-67', 'email': 'ivan.ivanov@email.com', 'birthday': '1990-03-15', 'region_id': 1, 'rr_name': 'Москва'}]

    # data = client.get("/applicant/seniority_w_salary?years=2").json()
    # assert data["seniority_w_salary"] == [{'v_id': 1, 'v_vacancy': 'UPPER-MIDDLE / TL Python Developer', 'v_seniority': 'P2Y310D', 'v_salary': 250000, 'r_avg_salary': 113671}, {'v_id': 6, 'v_vacancy': 'HR-менеджер', 'v_seniority': 'P4Y10D', 'v_salary': 80000, 'r_avg_salary': 50354}, {'v_id': 6, 'v_vacancy': 'HR-менеджер', 'v_seniority': 'P2Y30D', 'v_salary': 80000, 'r_avg_salary': 50354}, {'v_id': 9, 'v_vacancy': 'Маркетолог', 'v_seniority': 'P5Y220D', 'v_salary': 85000, 'r_avg_salary': 44030}, {'v_id': 9, 'v_vacancy': 'Маркетолог', 'v_seniority': 'P2Y300D', 'v_salary': 85000, 'r_avg_salary': 44030}, {'v_id': 10, 'v_vacancy': 'Маркетолог', 'v_seniority': 'P5Y70D', 'v_salary': 92000, 'r_avg_salary': 47524}, {'v_id': 10, 'v_vacancy': 'Маркетолог', 'v_seniority': 'P2Y270D', 'v_salary': 92000, 'r_avg_salary': 47524}, {'v_id': 11, 'v_vacancy': 'Маркетолог', 'v_seniority': 'P7Y250D', 'v_salary': 95000, 'r_avg_salary': 42057}, {'v_id': 11, 'v_vacancy': 'Маркетолог', 'v_seniority': 'P3Y270D', 'v_salary': 95000, 'r_avg_salary': 42057}, {'v_id': 12, 'v_vacancy': 'Маркетолог', 'v_seniority': 'P5Y40D', 'v_salary': 78000, 'r_avg_salary': 46861}, {'v_id': 12, 'v_vacancy': 'Маркетолог', 'v_seniority': 'P1Y30D', 'v_salary': 78000, 'r_avg_salary': 46861}, {'v_id': 13, 'v_vacancy': 'Маркетолог (B2B-направление)', 'v_seniority': 'P6Y250D', 'v_salary': 94000, 'r_avg_salary': 45276}, {'v_id': 13, 'v_vacancy': 'Маркетолог (B2B-направление)', 'v_seniority': 'P3Y150D', 'v_salary': 94000, 'r_avg_salary': 45276}, {'v_id': 14, 'v_vacancy': 'Маркетолог', 'v_seniority': 'P7Y10D', 'v_salary': 83000, 'r_avg_salary': 61883}, {'v_id': 14, 'v_vacancy': 'Маркетолог', 'v_seniority': 'P2Y30D', 'v_salary': 83000, 'r_avg_salary': 61883}, {'v_id': 17, 'v_vacancy': 'Маркетолог', 'v_seniority': 'P6Y130D', 'v_salary': 80000, 'r_avg_salary': 56381}, {'v_id': 17, 'v_vacancy': 'Маркетолог', 'v_seniority': 'P2Y180D', 'v_salary': 80000, 'r_avg_salary': 56381}, {'v_id': 18, 'v_vacancy': 'Маркетолог (Видеоконтент)', 'v_seniority': 'P4Y40D', 'v_salary': 86000, 'r_avg_salary': 50726}, {'v_id': 18, 'v_vacancy': 'Маркетолог (Видеоконтент)', 'v_seniority': 'P4Y120D', 'v_salary': 86000, 'r_avg_salary': 50726}, {'v_id': 20, 'v_vacancy': 'Маркетолог', 'v_seniority': 'P7Y130D', 'v_salary': 88000, 'r_avg_salary': 50354}, {'v_id': 20, 'v_vacancy': 'Маркетолог', 'v_seniority': 'P2Y210D', 'v_salary': 88000, 'r_avg_salary': 50354}, {'v_id': 23, 'v_vacancy': 'Ведущий инженер-проектировщик', 'v_seniority': 'P7Y160D', 'v_salary': 120000, 'r_avg_salary': 65347}, {'v_id': 23, 'v_vacancy': 'Ведущий инженер-проектировщик', 'v_seniority': 'P5Y300D', 'v_salary': 120000, 'r_avg_salary': 65347}, {'v_id': 24, 'v_vacancy': 'Маркетолог', 'v_seniority': 'P5Y310D', 'v_salary': 87000, 'r_avg_salary': 46176}, {'v_id': 24, 'v_vacancy': 'Маркетолог', 'v_seniority': 'P2Y240D', 'v_salary': 87000, 'r_avg_salary': 46176}, {'v_id': 28, 'v_vacancy': 'Маркетолог', 'v_seniority': 'P6Y160D', 'v_salary': 82000, 'r_avg_salary': 65347}, {'v_id': 28, 'v_vacancy': 'Маркетолог', 'v_seniority': 'P3Y60D', 'v_salary': 82000, 'r_avg_salary': 65347}]

    # Проблема с годом
    # data = client.get("/applicant/major_w_graduation?major=Менеджмент$year=15").json()
    # assert data["major_w_graduation"] == 

def test_vacancy(client):

    data = client.get("/vacancy/vacancy_status").json()
    assert data["vacancy_status"] == [{'id': 1, 'name': 'Маркетолог', 'status': 'открыта', 'category': 'Маркетинг', 'salary': 90000, 'opened_at': '2025-07-20', 'closed_at': None, 'deadline': '2025-09-10', 'region_id': 2}, {'id': 3, 'name': 'HR-специалист', 'status': 'открыта', 'category': 'HR', 'salary': 80000, 'opened_at': '2025-08-12', 'closed_at': None, 'deadline': '2025-09-30', 'region_id': 4}, {'id': 4, 'name': 'Веб-разработчик', 'status': 'открыта', 'category': 'IT', 'salary': 120000, 'opened_at': '2025-07-15', 'closed_at': None, 'deadline': '2025-09-20', 'region_id': 12}, {'id': 6, 'name': 'Системный администратор', 'status': 'открыта', 'category': 'IT', 'salary': 100000, 'opened_at': '2025-08-05', 'closed_at': None, 'deadline': '2025-09-25', 'region_id': 6}, {'id': 7, 'name': 'Менеджер по продажам', 'status': 'открыта', 'category': 'Маркетинг', 'salary': 70000, 'opened_at': '2025-07-01', 'closed_at': None, 'deadline': '2025-09-05', 'region_id': 5}, {'id': 9, 'name': 'Аналитик данных', 'status': 'открыта', 'category': 'IT', 'salary': 140000, 'opened_at': '2025-08-18', 'closed_at': None, 'deadline': '2025-09-22', 'region_id': 1}, {'id': 11, 'name': 'Тестировщик ПО', 'status': 'открыта', 'category': 'IT', 'salary': 110000, 'opened_at': '2025-07-28', 'closed_at': None, 'deadline': '2025-09-18', 'region_id': 10}, {'id': 13, 'name': 'DevOps-инженер', 'status': 'открыта', 'category': 'IT', 'salary': 160000, 'opened_at': '2025-08-10', 'closed_at': None, 'deadline': '2025-09-28', 'region_id': 2}, {'id': 14, 'name': 'Маркетолог (B2B-направление)', 'status': 'открыта', 'category': 'Маркетинг', 'salary': 100000, 'opened_at': '2025-08-03', 'closed_at': None, 'deadline': '2025-09-17', 'region_id': 1}]

    data = client.get("/vacancy/vacancy_deadline").json()
    assert data["vacancy_deadline"] == [{'id': 1, 'name': 'Маркетолог', 'status': 'открыта', 'category': 'Маркетинг', 'salary': 90000, 'opened_at': '2025-07-20', 'closed_at': None, 'deadline': '2025-09-10', 'region_id': 2}, {'id': 2, 'name': 'Python-разработчик', 'status': 'закрыта', 'category': 'IT', 'salary': 150000, 'opened_at': '2025-06-10', 'closed_at': '2025-08-25', 'deadline': '2025-07-30', 'region_id': 15}, {'id': 5, 'name': 'HR-менеджер', 'status': 'закрыта', 'category': 'HR', 'salary': 85000, 'opened_at': '2025-05-01', 'closed_at': '2025-06-15', 'deadline': '2025-05-30', 'region_id': 8}, {'id': 7, 'name': 'Менеджер по продажам', 'status': 'открыта', 'category': 'Маркетинг', 'salary': 70000, 'opened_at': '2025-07-01', 'closed_at': None, 'deadline': '2025-09-05', 'region_id': 5}, {'id': 8, 'name': 'Контент-менеджер', 'status': 'закрыта', 'category': 'Маркетинг', 'salary': 65000, 'opened_at': '2025-04-10', 'closed_at': '2025-06-01', 'deadline': '2025-05-20', 'region_id': 7}, {'id': 10, 'name': 'Инженер-проектировщик', 'status': 'закрыта', 'category': 'Инженерия', 'salary': 180000, 'opened_at': '2025-03-01', 'closed_at': '2025-05-10', 'deadline': '2025-04-20', 'region_id': 11}, {'id': 12, 'name': 'UX/UI дизайнер', 'status': 'закрыта', 'category': 'IT', 'salary': 130000, 'opened_at': '2025-06-05', 'closed_at': '2025-08-01', 'deadline': '2025-07-15', 'region_id': 1}]

    data = client.get("/vacancy/vacancy_category?category=IT").json()
    assert data["vacancy_category"] == [{'id': 2, 'name': 'Python-разработчик', 'status': 'закрыта', 'category': 'IT', 'salary': 150000, 'opened_at': '2025-06-10', 'closed_at': '2025-08-25', 'deadline': '2025-07-30', 'region_id': 15}, {'id': 4, 'name': 'Веб-разработчик', 'status': 'открыта', 'category': 'IT', 'salary': 120000, 'opened_at': '2025-07-15', 'closed_at': None, 'deadline': '2025-09-20', 'region_id': 12}, {'id': 6, 'name': 'Системный администратор', 'status': 'открыта', 'category': 'IT', 'salary': 100000, 'opened_at': '2025-08-05', 'closed_at': None, 'deadline': '2025-09-25', 'region_id': 6}, {'id': 9, 'name': 'Аналитик данных', 'status': 'открыта', 'category': 'IT', 'salary': 140000, 'opened_at': '2025-08-18', 'closed_at': None, 'deadline': '2025-09-22', 'region_id': 1}, {'id': 11, 'name': 'Тестировщик ПО', 'status': 'открыта', 'category': 'IT', 'salary': 110000, 'opened_at': '2025-07-28', 'closed_at': None, 'deadline': '2025-09-18', 'region_id': 10}, {'id': 12, 'name': 'UX/UI дизайнер', 'status': 'закрыта', 'category': 'IT', 'salary': 130000, 'opened_at': '2025-06-05', 'closed_at': '2025-08-01', 'deadline': '2025-07-15', 'region_id': 1}, {'id': 13, 'name': 'DevOps-инженер', 'status': 'открыта', 'category': 'IT', 'salary': 160000, 'opened_at': '2025-08-10', 'closed_at': None, 'deadline': '2025-09-28', 'region_id': 2}]

    data = client.get("/vacancy/vacancy_statistics_on_close").json()
    assert data["vacancy_statistics_on_close"] == [{'m_month_start': '2024-10-01', 'closed_count': 0}, {'m_month_start': '2024-11-01', 'closed_count': 0}, {'m_month_start': '2024-12-01', 'closed_count': 0}, {'m_month_start': '2025-01-01', 'closed_count': 0}, {'m_month_start': '2025-02-01', 'closed_count': 0}, {'m_month_start': '2025-03-01', 'closed_count': 0}, {'m_month_start': '2025-04-01', 'closed_count': 0}, {'m_month_start': '2025-05-01', 'closed_count': 1}, {'m_month_start': '2025-06-01', 'closed_count': 2}, {'m_month_start': '2025-07-01', 'closed_count': 0}, {'m_month_start': '2025-08-01', 'closed_count': 2}, {'m_month_start': '2025-09-01', 'closed_count': 0}]

    data = client.get("/vacancy/vacancy_resume_count?count=12").json()
    assert data["vacancy_resume_count"] == [{'id': 1, 'name': 'Маркетолог', 'status': 'открыта', 'category': 'Маркетинг', 'salary': 90000, 'opened_at': '2025-07-20', 'closed_at': None, 'deadline': '2025-09-10', 'region_id': 2}]

    data = client.get("/vacancy/vacancy_max_salary").json()
    assert data["vacancy_max_salary"] == [{'category': 'Инженерия', 'max_salary': 180000}, {'category': 'Маркетинг', 'max_salary': 100000}, {'category': 'IT', 'max_salary': 160000}, {'category': 'HR', 'max_salary': 85000}]

    data = client.get("/vacancy/compare_vacancy_completion?region_1=Москва&region_2=Санкт-Петербург").json()
    assert data["compare_vacancy_completion"] == [{'vwr_name': 'Москва', 'count': 5}, {'vwr_name': 'Санкт-Петербург', 'count': 15}]

    data = client.get("/vacancy/vacancy_longest_period?limit=5").json()
    assert data["vacancy_longest_period"] == [{'id': 2, 'name': 'Python-разработчик', 'status': 'закрыта', 'category': 'IT', 'salary': 150000, 'opened_at': '2025-06-10', 'closed_at': '2025-08-25', 'deadline': '2025-07-30', 'region_id': 15, 'period': 76}, {'id': 10, 'name': 'Инженер-проектировщик', 'status': 'закрыта', 'category': 'Инженерия', 'salary': 180000, 'opened_at': '2025-03-01', 'closed_at': '2025-05-10', 'deadline': '2025-04-20', 'region_id': 11, 'period': 70}, {'id': 12, 'name': 'UX/UI дизайнер', 'status': 'закрыта', 'category': 'IT', 'salary': 130000, 'opened_at': '2025-06-05', 'closed_at': '2025-08-01', 'deadline': '2025-07-15', 'region_id': 1, 'period': 57}, {'id': 8, 'name': 'Контент-менеджер', 'status': 'закрыта', 'category': 'Маркетинг', 'salary': 65000, 'opened_at': '2025-04-10', 'closed_at': '2025-06-01', 'deadline': '2025-05-20', 'region_id': 7, 'period': 52}, {'id': 5, 'name': 'HR-менеджер', 'status': 'закрыта', 'category': 'HR', 'salary': 85000, 'opened_at': '2025-05-01', 'closed_at': '2025-06-15', 'deadline': '2025-05-30', 'region_id': 8, 'period': 45}]


def test_progress(client):

    data = client.get("/progress/month_recent_interview").json()
    assert data["month_recent_interview"] == []

    data = client.get("/progress/rejected_resume_on_vacancy").json()
    assert data["rejected_resume_on_vacancy"] == [{'id': 2, 'full_name': 'Екатерина Миронова', 'phone': '+7 (926) 543-21-00', 'email': 'katya.marketing@example.com', 'birthday': None, 'region_id': 5}, {'id': 5, 'full_name': 'Алексей Смирнов', 'phone': '+7 (999) 123-45-67', 'email': 'alexey.smirnov@example.com', 'birthday': None, 'region_id': 1}, {'id': 11, 'full_name': 'Морозова Анастасия Викторовна', 'phone': '+7 (495) 123-45-67', 'email': 'a.morozova.pr@gmail.com', 'birthday': '1990-09-19', 'region_id': 16}, {'id': 17, 'full_name': 'Зайцева Татьяна Максимовна', 'phone': '+7 (920) 456-78-90', 'email': 't.zaytseva.job@gmail.com', 'birthday': '1992-11-12', 'region_id': 6}, {'id': 25, 'full_name': 'Олег Соловьёв', 'phone': '+7 (911) 999-88-77', 'email': 'oleg.sysadmin@example.com', 'birthday': None, 'region_id': 6}, {'id': 28, 'full_name': 'Волкова Екатерина Сергеевна', 'phone': '+7 (912) 345-67-89', 'email': 'volkova.ekaterina@mail.ru', 'birthday': '1994-05-15', 'region_id': 15}]

    data = client.get("/progress/resume_progress?resume_id=12").json()
    assert data["resume_progress"] == [{'stage': 'Отклик', 'stage_date': '2025-01-13'}, {'stage': 'Интервью', 'stage_date': '2025-01-18'}]

    data = client.get("/progress/avg_hiring_period").json()
    assert data["avg_hiring_period"] == [{'avg_hiring_period': 9.666666666666666}]

    data = client.get("/progress/statistics_on_denied").json()
    assert data["statistics_on_denied"] == [{'prev_stage': 'Отклик', 'rejected_cnt': 6, 'percent_of_all_rejections': 85.7}, {'prev_stage': 'Тестовое задание', 'rejected_cnt': 1, 'percent_of_all_rejections': 14.3}]

    data = client.get("/progress/old_interview").json()
    assert data["old_interview"] == [{'id': 1, 'full_name': 'Сергеев Даниил Александрович', 'phone': '+7 (999) 123-45-67', 'email': 'daniil.sergeev@email.com', 'birthday': '1991-08-14', 'region_id': 1, 'stage_date': '2025-01-12'}, {'id': 1, 'full_name': 'Сергеев Даниил Александрович', 'phone': '+7 (999) 123-45-67', 'email': 'daniil.sergeev@email.com', 'birthday': '1991-08-14', 'region_id': 1, 'stage_date': '2025-01-10'}, {'id': 3, 'full_name': 'Никита Васильев', 'phone': '+7 (915) 000-55-66', 'email': 'nikita.vas@example.com', 'birthday': None, 'region_id': 11, 'stage_date': '2025-01-16'}, {'id': 4, 'full_name': 'Мария Соловьева', 'phone': '+7 (902) 222-11-00', 'email': 'm.solovieva@example.com', 'birthday': None, 'region_id': 9, 'stage_date': '2025-01-18'}, {'id': 7, 'full_name': 'Смирнов Алексей Павлович', 'phone': '+7 (902) 345-67-89', 'email': 'a.smirnov@email.com', 'birthday': '1987-11-10', 'region_id': 4, 'stage_date': '2025-01-18'}, {'id': 10, 'full_name': 'Федорова Юлия Романовна', 'phone': '+7 (915) 987-65-43', 'email': 'y.fedorova.work@yandex.ru', 'birthday': '1995-01-05', 'region_id': 10, 'stage_date': '2025-01-21'}, {'id': 15, 'full_name': 'Анастасия Белая', 'phone': '+7 (925) 222-33-44', 'email': 'a.belaya@example.com', 'birthday': None, 'region_id': 12, 'stage_date': '2025-01-26'}, {'id': 21, 'full_name': 'Ирина Ковалева', 'phone': '+7 (912) 456-78-90', 'email': 'irina.k@example.com', 'birthday': None, 'region_id': 2, 'stage_date': '2025-02-01'}, {'id': 24, 'full_name': 'Лебедева Виктория Олеговна', 'phone': '+7 (927) 654-32-10', 'email': 'v.lebedeva.career@yandex.ru', 'birthday': '1993-04-25', 'region_id': 8, 'stage_date': '2025-01-26'}]


def test_analytics(client):
    
    data = client.get("/analytics/top_vacancy").json()
    assert data["top_vacancy"] == [{'v_name': 'DevOps-инженер', 'cnt': 1}, {'v_name': 'Менеджер по продажам', 'cnt': 1}, {'v_name': 'Системный администратор', 'cnt': 1}, {'v_name': 'Тестировщик ПО', 'cnt': 1}, {'v_name': 'HR-менеджер', 'cnt': 1}]

    data = client.get("/analytics/new_cv").json()
    assert data["new_cv"] == [{'resumes_count': 28}]

    data = client.get("/analytics/dynamics_of_applies").json()
    assert data["dynamics_of_applies"] == [{'month': '2025-09-01', 'resumes_count': 28}]

    data = client.get("/analytics/top_region").json()
    assert data["top_region"] == [{'r_name': 'Москва', 'rc_total': 3}]
    
    
def test_optimization(client):

    data = client.get("/optimization/duplications").json()
    assert data["duplications"] == [{'dup_type': 'phone', 'value': '+7 (999) 123-45-67', 'cnt': 2}]
    
    data = client.get("/optimization/duplications").json()
    assert data["duplications"] == [{'dup_type': 'phone', 'value': '+7 (999) 123-45-67', 'cnt': 2}]

    data = client.get("/optimization/null_field").json()
    assert data["null_field"] == [{'id': 9, 'full_name': 'Соколова Анна Дмитриевна'}, {'id': 15, 'full_name': 'Анастасия Белая'}, {'id': 13, 'full_name': 'Григорьев Иван Андреевич'}, {'id': 27, 'full_name': 'Максим Тарасов'}, {'id': 6, 'full_name': 'Кузнецова Ольга Викторовна'}, {'id': 22, 'full_name': 'Иванова Ольга Игоревна'}, {'id': 20, 'full_name': 'Кузнецова Мария Андреевна'}, {'id': 8, 'full_name': 'Иванов Иван Иванович'}, {'id': 21, 'full_name': 'Ирина Ковалева'}, {'id': 16, 'full_name': 'Петрова Алиса Кирилловна'}, {'id': 5, 'full_name': 'Алексей Смирнов'}, {'id': 28, 'full_name': 'Волкова Екатерина Сергеевна'}, {'id': 18, 'full_name': 'Семенова Екатерина Олеговна'}, {'id': 3, 'full_name': 'Никита Васильев'}, {'id': 1, 'full_name': 'Сергеев Даниил Александрович'}, {'id': 12, 'full_name': 'Новикова Дарья Павловна'}, {'id': 11, 'full_name': 'Морозова Анастасия Викторовна'}, {'id': 2, 'full_name': 'Екатерина Миронова'}, {'id': 14, 'full_name': 'Козлова Елена Александровна'}, {'id': 7, 'full_name': 'Смирнов Алексей Павлович'}, {'id': 26, 'full_name': 'Сергей Иванов'}, {'id': 4, 'full_name': 'Мария Соловьева'}, {'id': 17, 'full_name': 'Зайцева Татьяна Максимовна'}, {'id': 19, 'full_name': 'Дмитрий Орлов'}, {'id': 23, 'full_name': 'Васильев Дмитрий Андреевич'}, {'id': 24, 'full_name': 'Лебедева Виктория Олеговна'}, {'id': 10, 'full_name': 'Федорова Юлия Романовна'}, {'id': 25, 'full_name': 'Олег Соловьёв'}]

    # data = client.get("/optimization/index_w_criteria").json()
    # assert data["index_w_criteria"] == []

    data = client.get("/optimization/bad_vacancies").json()
    assert data["bad_vacancies"] == []






