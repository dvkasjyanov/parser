"""Сохранение:

Основные данные (ФИО, контакты, город, дата рождения, вакансия, зарплата) — в основной таблице/структуре.

Навыки — в отдельной таблице/структуре, связанной с кандидатом (для последующего поиска по навыкам).

Опыт работы и образование — можно сохранять как отдельные блоки текста или структурировать по элементам 
(если потребуется для автоматического анализа).

Дополнительная информация — отдельный раздел/поле для хранения любых данных, не попавших в основные категории."""


import os
from docx import Document
from PyPDF2 import PdfReader
from dotenv import load_dotenv
import re

# Файлы
from utils.logger import create_logger
from utils.timer import timer
import extractor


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
    
    if '.doc' in filepath:  # Учитывает и .doc, и .docx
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
    


# Создание словаря

def construct_dict(data_str: str) -> dict:
    """
    Парсит данные из файла и помещает их в словарь.

    Args:
        data_str(str): Текст, подготовленный для обработки.

    Returns:
        d(dict): Словарь с необходимыми ключами.
    """
    d = {}

    d["ФИО"] = extractor.extract_name(data_str)
    d["Телефон"] = extractor.extract_phone(data_str) 
    d["Email"] = extractor.extract_email(data_str)
    d["Город"] = extractor.extract_city(data_str)
    d["Дата рождения"] = extractor.extract_birthday(data_str)
    d["Вакансия"] = extractor.extract_vacancy(data_str)
    d["Зарплата"] = extractor.extract_sallary(data_str)
    d["Опыт работы"] = extractor.extract_experience(data_str)
    d["Образование"] = extractor.extract_education(data_str)
    d["Навыки"] = extractor.extract_skills(data_str)

    '''Дополнительная информация.
    Если в резюме присутствует дополнительная информация, 
    которая не относится к описанным выше разделам, её необходимо 
    сохранять в отдельный раздел "Дополнительная информация".'''

    other = data_str
    for key, value in d.items():        
        if value != '':
            other = other.replace(value, '')
            
    words_to_remove = r'Контактная|информация|Резюме|\*|Имя|\:|\n|,|Город|Телефон|Email|Желаемый|уровень|заработной|платы|\(|\bна\b|руки|\)|\bот\b|Россия'

    for word in words_to_remove.split(' '):
        other = other.replace(word, '')
    
    other = re.sub(words_to_remove, '', other).strip()

    d["Другое"] = other

    return d



# Создание markdown-файла 

def save_to_md(data_dict: dict, filename: str):
    """Процедура, создающая файл .md с результатами парсинга.
    
    Args:
        data_dict(dict): словарь с данными
        filename(str): имя файла .md
    """
    md_file = ''
    for key, value in  data_dict.items():
        md_file += key + ': ' + value + '\n\n'
    
    with open(filename, "w") as f:
        f.write(md_file)   



@timer
def parse_docs(input_dir: str, output_dir: str):
    """Обработать все файлы в input_dir и сохранить результат в output_dir

    Args:
        input_dir(str): Путь к директории с данными
        output_dir(str): Путь к директории с выводами
        logger(loguru_logger): Логгер
    """
    for file in os.listdir(input_dir):  # Список имён файлов и папок в директории
        # logger.info(file)
        input_path = os.path.join(input_dir, file)

        cv_str = read_doc(input_path)  # Читаем житие (CV, или Curriculum Vitae)
        data_dict = construct_dict(cv_str)
        
        file_name, file_extension = os.path.splitext(file)
        
        output_file_name = file_name + '.md'
        output_path = os.path.join(output_dir, output_file_name)

        # logger.info('Формат обработанного файла: ' + file_extension)
        # logger.info('Сохранен в: ' + output_path)

        save_to_md(data_dict, output_path)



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
   



