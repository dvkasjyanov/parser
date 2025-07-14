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
import re

from loguru import logger

# Файлы
from utils.logger import create_logger
from utils.timer import timer
from parser.extractor import Extractor

keywords = ['Резюме', 'Имя', 'Номер телефона', 'Номер', 'Электронная почта', 'Должность', 'Позиция', 
            'рублей', 'евро', 'долларов', 'на руки', 'Дополнительная информация', 'Россия', 
            'Желаемый уровень заработной платы', 'Контактная информация']


# Чтение документа 

def read_doc(filepath: str) -> str:
    """
    Читает текст из файлов .doc, .docx и .pdf по их пути.

    Args:
        filepath(str): Путь до файла.

    Returns:
        text(str): Текст, извлеченный из файла.

    Убираем все символы '*' в строке для упрощения регулярных выражений.
    
    \xa0 - неразрывный пробел в кодировке Unicode. 
    Может помешать при парсинге. Заменяем на обычный пробел.
    """
    
    if (filepath.endswith('.doc')) or (filepath.endswith('.docx')):
        text = []
        document = Document(filepath)
        for paragraph in document.paragraphs:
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
        print("Неподдерживаемый формат! Поддерживает только .doc, .docx и .pdf!")
    

  
# Сохранение в json

def save_to_json(data_dict: dict, filename: str):
    """Сохраняет словарь в .json файл.

    Args:
        data_dict (dict): Данные для сохранения.
        filename (str): Имя .json файла.
    """
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data_dict, f, ensure_ascii=False, indent=4)



@timer
def parse_docs(input_dir: str, output_dir: str):
    """Обрабатывает все файлы в input_dir и сохраняет результат в output_dir.

    Args:
        input_dir(str): Путь к директории с данными
        output_dir(str): Путь к директории с выводами
    """
    for file in os.listdir(input_dir):  # Список имён файлов и папок в директории
        #logger.info(file)
        input_path = os.path.join(input_dir, file)

        cv_str = read_doc(input_path)  # Читаем житие (CV, или Curriculum Vitae)
        data_dict = Extractor(cv_str)  # Парсинг


        # Данная часть кода выносит текст с дополнительной информацией.
        # Если не применять __reversed__, то мы не сможем убрать
        # из текста 'Навыки', 'Опыт работы' и т.д. Поэтому начинаем убирать
        # крупные части текста в первую очередь.
        for key, value in data_dict.items().__reversed__():
            cv_str = cv_str.replace(key, '').replace(value, '')

        for word in keywords:
            cv_str = cv_str.replace(word, '')
        
        data_dict['Дополнительная информация'] = cv_str.strip('\n :,()').replace('(', '').replace(')', '')



        file_name, file_extension = os.path.splitext(file)
        
        output_file_name = file_name + '.json'
        output_path = os.path.join(output_dir, output_file_name)

        #logger.info('Формат обработанного файла: ' + file_extension)
        #logger.info('Сохранен в: ' + output_path)

        save_to_json(data_dict, output_path)



#----------------------------------------------------------------------------------------------------------



if __name__ == "__main__":

    # Загрузка переменных окружения
    load_dotenv()
    input_dir = os.environ.get('INPUT_DIR')
    output_dir = os.environ.get('OUTPUT_DIR')
    log_dir = os.environ.get('LOG_DIR')
    print(log_dir)

    # logger = create_logger(os.path.join('/log1/', 'doc_parser.log'))
    
    parse_docs(input_dir, output_dir)
