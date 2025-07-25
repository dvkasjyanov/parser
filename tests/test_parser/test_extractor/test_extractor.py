import os
from dotenv import load_dotenv
import pytest
import json

from src.parser.extractor import Extractor, char_to_strip


# Данные для тестов хранятся в data/test_data

load_dotenv()
test_data_dir = os.environ.get('TEST_DATA_DIR', 'data/test_data')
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
def test_Extractor(txt_file, json_file):
    with open(txt_file) as t, open(json_file) as j:
        input_text = t.read().replace('\\n', '\n').strip(char_to_strip)
        expected_dict = json.load(j)

    assert Extractor(input_text) == expected_dict

# TODO: тест не проходит(