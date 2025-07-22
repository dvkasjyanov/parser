'''
Исключения:

FileNotFoundError - файл не найден. Стандартное питонячье исключение.

zipfile.BadZipFile - неправильный формат / некорректный или битый zip.
KeyError - отсутствует word/document.xml.
xml.etree.ElementTree.ParseError - битый zip.
'''

from docx.opc.exceptions import PackageNotFoundError
import os
from dotenv import load_dotenv
import pytest

from src.parser.doc_parser import read_doc


# Данные для тестов хранятся в data/test_data

load_dotenv()
test_data_dir = os.environ.get('TEST_DATA_DIR', 'data/test_data')
test_read_doc_dir = os.path.join(test_data_dir, 'test_read_doc')

all_files = os.listdir(test_read_doc_dir)

txt_files = sorted([f for f in all_files if f.endswith('.txt')])
other_files = sorted([f for f in all_files if not f.endswith('.txt')])


file_pairs = [
    (
        os.path.join(test_read_doc_dir, doc),
        os.path.join(test_read_doc_dir, txt)
    )
    for doc, txt in zip(other_files, txt_files)
]

@pytest.mark.parametrize("cv_document, txt_file", file_pairs)
def test_read_doc(cv_document: str, txt_file: str):
    with open(txt_file, 'r', encoding="utf-8") as expected_text:
        expected_text = expected_text.read()

    def normalize(text: str) -> str:
        return (
            text.strip()
            .replace('\xa0', ' ')   # убираем неразрывные пробелы
            .replace('\r\n', '\n')  # приводим все переводы строк к \n
            .replace('\r', '\n')
        )
    
    cv_document = normalize(read_doc(cv_document))
    expected_text = normalize(expected_text)

    assert cv_document == expected_text.replace('\\n', '\n')


# TODO: тест не проходит