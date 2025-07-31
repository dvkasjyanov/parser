import pytest

from src.extractor.extractor import Extractor


@pytest.mark.parametrize(
    "text, intermediate_parse, expected_text", 
    [
        ('Константинопольский Константин Константинович, 30.02.1999. \n Увлекаюсь гончарным делом.',
        {'ФИО': 'Константинопольский Константин Константинович', 'Дата рождения': '30.02.1999'},
        'Увлекаюсь гончарным делом.'),
        ('Зубенко Михаил Петрович, 8 (800) 555-35-35, 01.01.1991. \n Люблю печь хлеб.',
        {'ФИО': 'Зубенко Михаил Петрович', 'Телефон': '8 (800) 555-35-35', 'Дата рождения': '01.01.1991'},
        'Люблю печь хлеб.'),

    ],
)
def test_extract_additional_data(text, intermediate_parse, expected_text):
    extractor = Extractor()
    assert extractor.extract_additional_data(text, intermediate_parse) == expected_text


