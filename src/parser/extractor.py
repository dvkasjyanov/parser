"""Экстракторы. Парсят конкретные поля, используя регулярные выражения.

    Args:
        text(str): Текстовая информация из файла.

    Returns:
        str: Текст, извлеченный из файла.

        Вернёт пустую строку, если нет совпадений.

        Отдельный экстрактор для дополнительной информации 
        прописывать нет смысла, т.к. он зависит от остальных
        экстракторов. В этом случае, эти экстракторы
        будут запускаться дважды, что не оптимально.
    """

import re

def extract_name(text: str) -> str:
    '''Полное имя кандидата.
    Ищем ФИО. Если не нашли - ищем фамилию и имя, либо имя и отчество.'''
    match = re.search(r'\b[А-ЯЁ][а-яё]* +[А-ЯЁ][а-яё]* +[А-ЯЁ][а-яё]*\b', text)
    if not match:
        match = re.search(r'\b[А-ЯЁ][а-яё]* +[А-ЯЁ][а-яё]*\b', text)
    if match:
        return match.group()
    return '' 
    
def extract_phone(text: str) -> str:
    '''Один или несколько контактных номеров.'''
    match = re.search(r"\+?\d?[ -]?\(?\d{3}\)?[ -]?\d{3}[ -]?\d{2}[ -]?\d{2}", text)
    if match:
        return match.group()
    return '' 

def extract_email(text: str) -> str:
    '''Электронная почта.'''
    match = re.search(r'\b[\w\.]+[^.]@[^.]\w+\.\w{2,}\b', text)
    if match:
        return match.group()
    return ''

def extract_city(text: str) -> str:
    '''Город проживания или желаемый город работы.'''
    match = re.search(r'\b(Город|город|Гор.|гор.|Г.|г.)\b[:-]? ?([А-ЯЁ][а-яё]+[ -][А-ЯЁ][а-яё]+)', text)
    if match:   
        return match.group(2)
    return ''

def extract_birthday(text: str) -> str:
    '''Полная дата или только год.'''
    match = re.search(r'(Дата рождения):? ?(\d\d.?\d\d.?\d\d\d\d)', text)
    if match:   
        return match.group(2)
    return ''

def extract_vacancy(text: str) -> str:
    '''Желаемая должность/позиция.'''
    match = re.search(r'(Должность: *|Вакансия: *|Позиция: *)([ \/A-Za-z\-А-ЯЁа-яё]*)', text)
    if match:
        return match.group(2)
    return ''

def extract_sallary(text: str) -> str:
    '''Желаемый уровень заработной платы:
    Сумма и валюта (если указано).'''
    match = re.search(r'([\d \.]+)(рублей|евро|долларов)', text)
    if match:
        return str(match.group(1)) + str(match.group(2))
    return ''


# (.*) - жадина-говядина
# Пытается дойти до самого последнего совпадения (до конца файла -_- @pic_related). 
# (.*?) - гигачадовская регулярка-альтруист

def extract_experience(text: str) -> str:
    '''Весь раздел с опытом работы:
    - Должность;
    - Период работы.'''
    match = re.search(r'(Опыт работы[ :]?)(.*?)(Достижения|Образование|Навыки|\Z)', text, re.DOTALL)
    if match:
        return match.group(2)
    return ''

def extract_education(text: str) -> str:
    '''Весь раздел с образованием:
    - Учебное заведение;
    - Специальность;
    - Год выпуска.'''
    match = re.search(r'(Образование[ :]?)(.*?)(Достижения|Опыт работы|Навыки|\Z)', text, re.DOTALL)
    if match:
        return match.group(2)
    return ''

def extract_skills(text: str) -> str:
    '''Навыки
    Список навыков (желательно парсить каждый навык отдельно для дальнейшей работы с ними).'''
    match = re.search(r'(Навыки[ :]?)(.*?)(Достижения|Опыт работы|Образование|\Z)', text, re.DOTALL)
    if match:
        return match.group(2)
    return ''