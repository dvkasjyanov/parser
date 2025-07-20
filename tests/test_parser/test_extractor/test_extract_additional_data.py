import pytest

from src.parser.extractor import *


@pytest.mark.parametrize(
    "text, intermediate_parse, expected_text", 
    [
        ('Константинопольский Константин, 30.02.1999. \n Увлекаюсь гончарным делом.',
        {'Имя': 'Константинопольский Константин', 'Дата рождения': '30.02.1999'},
        'Увлекаюсь гончарным делом.'),

    ],
)
def test_extract_additional_data(text, intermediate_parse, expected_text):
    assert extract_additional_data(text, intermediate_parse) == expected_text


