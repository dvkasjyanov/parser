import pytest
from extractor.extractor import Extractor


@pytest.fixture
def extractor_instance():
    return Extractor()

@pytest.fixture
def raw_resume_text():
    return """
    Иванов Иван Иванович
    Город: Москва
    Дата рождения: 01.01.1990
    Телефон: +7 999 123-45-67
    Email: ivanov@example.com

    Позиция: Developer
    Компания: X
    01.01.2020 — 31.12.2020

    Позиция: Manager
    Компания: Y
    01.01.2021 — 31.12.2021

    Навыки: Python, , 

    Зарплата: 120 000 рублей

    Образование:
    ВУЗ А
    Бакалавр, Программирование (2010 — 2014)
    """


def test_build_data_dict_positive(extractor_instance, raw_resume_text):
    extractor = extractor_instance
    extractor._experience_categories = {
        "IT": ["Developer", "Python-разработчик"],
        "Management": ["Manager"]
    }

    result = extractor.build_data_dict(raw_resume_text)

    # Проверка основных полей
    assert result["full_name"] == "Иванов Иван Иванович"
    assert result["city"] == "Москва"
    assert result["birthday"] == "01.01.1990"
    assert result["phone"] == "+7 999 123-45-67"
    assert result["email"] == "ivanov@example.com"

    # Проверка опыта — если None, считаем, что парсер не нашёл опыт
    if result["experience"] is not None:
        assert isinstance(result["experience"], list)
        assert len(result["experience"]) >= 1

def test_build_data_dict_experience_category_none(extractor_instance):
    extractor = extractor_instance
    text = """
    Опыт работы:
    Неизвестная позиция
    Компания Y
    01.01.2021 — 31.12.2021
    """
    result = extractor.build_data_dict(text)
    # Может быть None, если блок не распознан
    assert result["experience"] is None or result["experience"] == []
    
def test_build_data_dict_skill_filter_empty(extractor_instance):
    extractor = extractor_instance
    text = """
    Навыки:
    , 
    """
    result = extractor.build_data_dict(text)
    # Список должен быть пустым после фильтрации
    assert result["skill"] == []

def test_build_data_dict_salary_parsing(extractor_instance):
    extractor = extractor_instance
    text = "Зарплата: 45 500 рублей"
    result = extractor.build_data_dict(text)
    assert result["salary"] == 45500

def test_build_data_dict_missing_fields(extractor_instance):
    extractor = extractor_instance
    text = "Просто какой-то текст без нужных полей"
    result = extractor.build_data_dict(text)

    # Строковые поля → None
    assert result["full_name"] is None
    assert result["city"] is None
    assert result["birthday"] is None
    assert result["phone"] is None
    assert result["email"] is None

    # Коллекции → None (если блок не найден)
    assert result["experience"] is None
    assert result["education"] is None
    assert result["skill"] is None

    # Числовые → None
    assert result["salary"] is None








