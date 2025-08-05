import os
import ast
from unittest.mock import patch  # Для адекватной обработки спецсимволов по типу '\n'
import pytest
import json

from extractor.extractor import Extractor
from tests.helpers import MockConfig


# Данные для тестов хранятся в data/test_data

config = MockConfig()

test_data_dir = config.test_data_dir
test_extractor_dir = os.path.join(test_data_dir, 'test_extractor')

txt_files = sorted([f for f in os.listdir(test_extractor_dir) if f.endswith('.txt')])
json_files = sorted([f for f in os.listdir(test_extractor_dir) if f.endswith('.json')])

file_pairs = [
    (
        os.path.join(test_extractor_dir, txt),
        os.path.join(test_extractor_dir, json)
    )
    for txt, json in zip(txt_files, json_files)
]

@pytest.mark.parametrize("txt_file, json_file", file_pairs)
def test_extract_all(txt_file, json_file):
    extractor = Extractor()

    with open(txt_file) as t, open(json_file) as j:
        raw_input_text = t.read()
        input_text = ast.literal_eval(raw_input_text)  # Для адекватной обработки спецсимволов по типу '\n'
        expected_dict = json.load(j)

    assert extractor.extract_all(input_text) == expected_dict


def test_extract_all_wo_addition():
    text = "ФИО: Касьянов Даниил\nГород: Тарко-Сале"
    extractor = Extractor()
    with patch("extractor.extractor.logger.warning") as mock_warning:
        result = extractor.extract_all(text)

    assert "Дополнительная информация" in result
    assert result["Дополнительная информация"] == ""

    mock_warning.assert_any_call(
        "При парсинге поле 'Дополнительная информация' оказалось пустым. Проверьте файл и шаблон регулярного выражения."
    ) 