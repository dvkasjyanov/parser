import json
import re
from typing import Optional
from loguru import logger


class Extractor:

    # Шаблоны для парсинга.
    _dict_re_templates = {
            "ФИО": r'((\b[А-ЯЁ][а-яё]*)? +[А-ЯЁ][а-яё]* +[А-ЯЁ][а-яё]*\b)',
            "Телефон": r'(\+?\d?[ -]*\(?\d{3}\)?[ -]*\d{3}[ -]*\d{2}[ -]*\d{2})',
            "Email": r'(\b[\w\.]+[^.]@[^.]\w+\.\w{2,}\b)',
            "Город": r'\b(?:Город|город|Гор.|гор.|Г.|г.)\b[:-]? ?([А-ЯЁ][а-яё]+([ -]*[а-яё]+)?([ -]*[А-ЯЁ][а-яё]+)?)',
            "Дата рождения": r'(?:Дата рождения)?:? ?(\d\d.\d\d.\d\d\d\d)',
            "Вакансия": r'(?:Должность|Вакансия|Позиция):? *[\n]*([0-9 \/A-Za-z\-А-ЯЁа-яё\(\)]*)',
            "Зарплата": r'((от|От|до|До)?\s*[\d\s.]+\s*(руб(?:лей)?|евро|доллар(?:ов)?))',
            "Опыт работы": r'(?:Опыт работы[ :]?)([\s\S]*?)(?:Достижения|Образование|Навыки|\Z)',
            "Образование": r'(?:Образование[ :]?)([\s\S]*?)(?:Достижения|Опыт работы|Навыки|\Z)',
            "Навыки": r'(?:Навыки[ :]?)([\s\S]*?)(?:Достижения|Опыт работы|Образование|\Z)'
        }

    # Ключевые слова, которые нужно будет убрать из текста после парсинга.
    _keywords = ['ФИО', 'Телефон', 'Email', 'Город', 'Дата рождения', 'Вакансия', 'Зарплата', 'Опыт работы',
                'Образование', 'Навыки', 'Резюме', 'Имя', 'Номер телефона', 'Номер', 'Электронная почта', 
                'Должность', 'Позиция', 'Родился', 'родился', 'рублей', 'евро', 'долларов', 'на руки', 
                'Дополнительная информация', 'Россия', 'Желаемый уровень заработной платы', 'Контактная информация']

    # Символы, которые нужно убрать слева и справа от основного текста.
    _char_to_strip = '\n\t :,().'

    # Порядок очистки полей из текста от самых больших до самых легковесных 
    _priority = [
        "Опыт работы",
        "Образование",
        "Навыки",
        "Вакансия",
        "ФИО",
        "Телефон",
        "Email",
        "Город",
        "Дата рождения",
        "Зарплата",
    ]


    def extract_by_pattern(self, pattern: str, text: str, groups: Optional[list[int]] = None) -> str:
        '''Парсинг конкретного поля по шаблону регулярного выражения.
        Вернёт пустую строку, если нет совпадений.

        Args:
            pattern (str): Шаблон регулярного выражения.
            text (str): Текст, по которому производится парсинг.
            groups (Optional[list[int]] = None): Список выводимых групп в регулярном выражении. 
        Returns:
            str: Текст, извлеченный из файла.
        '''

        match = re.search(pattern, text)

        if not match:
            return ''
    
        if groups:
            parts = []
            for i in groups:
                try:
                    part = match.group(i)
                    if part:
                        parts.append(part.strip())
                except IndexError:
                    continue
            return ' '.join(parts).strip()
        else:
            return match.group(1).strip() if match.group(1) else ''
        

    def extract_additional_data(self, text: str, intermediate_parse: dict) -> str:
        '''Парсит текст с дополнительной информацией.
        
        Args:
            text (str): Текст документа, который нужно распарсить.
            intermediate_parse (dict): Словарь с результатами парсинга основных полей.

        Returns:
            str: Текст поля "Дополнительная информация".
        '''

        for field in self._priority:
            parsed_field = intermediate_parse.get(field, None)
            text = text.replace(parsed_field, "")

        for word in self._keywords:
            text = text.replace(word, "")

        if text.endswith('.'):
            text = text.strip(self._char_to_strip) + '.'
        else:
            text = text.strip(self._char_to_strip)

        additional_data = re.sub(r'\n[^A-Za-zА-ЯЁа-яё0-9]*\n', '\n', text)  # Убираем мусорные куски строк без букв и цифр
        
        return additional_data
    

    def extract_all(self, text: str) -> dict[str]:
        '''Парсинг файла по всем полям целиком. Возвращает словарь с найденными по шаблонам значениями.

        Args:
            text (str): Текст документа, который нужно распарсить.
        Returns:
            dict: Словарь с результатами парсинга.
        '''
        
        dict_parse = {}

        for field, pattern in self._dict_re_templates.items():
            dict_parse[field] = self.extract_by_pattern(pattern, text)
            if not dict_parse[field]:
                # logger
                logger.warning(f"При парсинге поле '{field}' оказалось пустым. Проверьте файл и шаблон регулярного выражения.")

        dict_parse['Дополнительная информация'] = self.extract_additional_data(text, dict_parse)
        if not dict_parse['Дополнительная информация']:
                # logger
                logger.warning(f"При парсинге поле 'Дополнительная информация' оказалось пустым. Проверьте файл и шаблон регулярного выражения.")

        return dict_parse
    

    def save_to_json(self, data_dict: dict, filename: str):
        """Сохраняет словарь в .json файл.

        Args:
            data_dict (dict): Данные для сохранения.
            filename (str): Имя .json файла.
        """
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data_dict, f, ensure_ascii=False, indent=4)