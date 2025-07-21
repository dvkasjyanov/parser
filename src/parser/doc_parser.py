"""Сохранение:

Основные данные (ФИО, контакты, город, дата рождения, вакансия, зарплата) — в основной таблице/структуре.

Навыки — в отдельной таблице/структуре, связанной с кандидатом (для последующего поиска по навыкам).

Опыт работы и образование — можно сохранять как отдельные блоки текста или структурировать по элементам 
(если потребуется для автоматического анализа).

Дополнительная информация — отдельный раздел/поле для хранения любых данных, не попавших в основные категории."""


import json
import os
from docx import Document
from PyPDF2 import PdfReader
from dotenv import load_dotenv

from loguru import logger

# Файлы
from utils.logger import create_logger
from utils.timer import timer
from parser.extractor import Extractor


# Чтение документа 

def read_doc(filepath: str) -> str:
    """
    Читает текст из файлов .docx и .pdf по их пути.

    Args:
        filepath(str): Путь до файла.

    Returns:
        text(str): Текст, извлеченный из файла.

    Убираем все символы '*' в строке для упрощения регулярных выражений.
    
    \xa0 - неразрывный пробел в кодировке Unicode. 
    Может помешать при парсинге. Заменяем на обычный пробел.
    """
    
    # Библиотека docx не работает с .doc!

    if filepath.endswith('.docx'):
        text = []
        document = Document(filepath)
        for paragraph in document.paragraphs:
            if paragraph == '':
                continue
            text.append(paragraph.text)
        return '\n'.join(text).replace("*", "").replace('\xa0', ' ')

    elif filepath.endswith('.pdf'):
        text = ''
        reader = PdfReader(filepath)
        for page in reader.pages:
            if page.extract_text():  # Защита от None
                text += page.extract_text()
        return text.replace("*", "").replace('\xa0', ' ')
    
    else:
        print("Неподдерживаемый формат! Поддерживает только .docx и .pdf!")
        # TODO: создать свой эксепшн для некорректного формата
        # try except (Exception)
    

  
# Сохранение в json

def save_to_json(data_dict: dict, filename: str):
    """Сохраняет словарь в .json файл.

    Args:
        data_dict (dict): Данные для сохранения.
        filename (str): Имя .json файла.
    """
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data_dict, f, ensure_ascii=False, indent=4)
        
# TODO: проверка существования json, путь нужный etc.



@timer
def parse_docs(input_dir: str, output_dir: str):
    """Обрабатывает все файлы в input_dir и сохраняет результат в output_dir.

    Args:
        input_dir(str): Путь к директории с данными.
        output_dir(str): Путь к директории с выводами.
    """
    for file in os.listdir(input_dir):  # Список имён файлов и папок в директории
        logger.info(file)
        input_path = os.path.join(input_dir, file)

        cv_str = read_doc(input_path)  # Читаем житие (CV, или Curriculum Vitae)
        data_dict = Extractor(cv_str)  # Парсинг

        file_name, file_extension = os.path.splitext(file)
        
        output_file_name = f"{file_name}.json"
        output_path = os.path.join(output_dir, output_file_name)

        logger.info(f'Формат обработанного файла: {file_extension}')
        logger.info(f'Сохранен в: {output_path}')

        save_to_json(data_dict, output_path)



#----------------------------------------------------------------------------------------------------------



if __name__ == "__main__":

    # Загрузка переменных окружения из .env
    load_dotenv()
    input_dir = os.environ.get('INPUT_DIR', 'data/cv_examples')  # Второй параметр - по умолчанию.
    output_dir = os.environ.get('OUTPUT_DIR', 'output/')
    log_dir = os.environ.get('LOG_DIR', 'logs/')
    print(log_dir)

    # Работаем с путём относительно директории проекта!
    # /logs/ - попытается залезть в корневую директорию, нет доступа без sudo (и хорошо).
    logger = create_logger(os.path.join('logs/', 'doc_parser.log'))
    
    parse_docs(input_dir, output_dir)
