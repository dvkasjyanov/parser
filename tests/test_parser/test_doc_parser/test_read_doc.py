'''
Исключения:

FileNotFoundError - файл не найден. Стандартное питонячье исключение.

zipfile.BadZipFile - неправильный формат / некорректный или битый zip.
KeyError - отсутствует word/document.xml.
xml.etree.ElementTree.ParseError - битый zip.
'''

from docx.opc.exceptions import PackageNotFoundError
import pytest

from src.parser.doc_parser import read_doc 

# with open('test_extractor/1.docx') as f:
#     first_text = f.read()

# @pytest.mark.parametrize(
#     "filepath, expected_text", 
#     [
#         ("1.docx", f),
#         ],
#     )
# def test_read_doc(filepath: str, expected_text: str):
#     assert read_doc(filepath) == expected_text


@pytest.mark.parametrize(
    "expected_exception, filepath", 
    [
        (PackageNotFoundError, "not_existing_file.docx"),
        (FileNotFoundError, "not_existing_file.pdf")
        ],
    )
def test_read_doc_w_error(expected_exception, filepath: str):
    with pytest.raises(expected_exception):
        read_doc(filepath)