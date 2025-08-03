# import ast
# import os  # Для обработки текстовых файлов
# import pytest

# from reader.reader import Reader
# from utils.config import Config


# config = Config()
# test_data_dir = config.test_data_dir
# test_reader_dir = os.path.join(test_data_dir, 'test_reader')

# all_files = os.listdir(test_reader_dir)

# txt_files = sorted([f for f in all_files if f.endswith('.txt')])
# other_files = sorted([f for f in all_files if not f.endswith('.txt')])


# file_pairs = [
#     (
#         os.path.join(test_reader_dir, doc),
#         os.path.join(test_reader_dir, txt)
#     )
#     for doc, txt in zip(other_files, txt_files)
# ]

# @pytest.mark.parametrize("cv_document, txt_file", file_pairs)
# def test_reader(cv_document: tuple[str, str], txt_file: str):
#     with open(txt_file, 'r', encoding="utf-8") as t:
#         raw_expected_text = t.read()
#         expected_text = ast.literal_eval(raw_expected_text)
    
#     reader = Reader()
#     cv_document = reader.read_file(cv_document)

#     assert cv_document == expected_text


# # TODO:
# '''
# Исключения:

# FileNotFoundError - файл не найден. Стандартное питонячье исключение.

# zipfile.BadZipFile - неправильный формат / некорректный или битый zip.
# KeyError - отсутствует word/document.xml.
# xml.etree.ElementTree.ParseError - битый zip.
# '''