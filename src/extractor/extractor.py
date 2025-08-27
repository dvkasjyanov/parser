from datetime import date
from pprint import pprint
import re
from typing import Dict, List, Optional
from loguru import logger


class Extractor:
    """Достаёт информацию из текста по шаблонам регулярных выражений."""

    # Шаблоны для парсинга.
    _dict_re_templates = {
        "ФИО": r"((\b[А-ЯЁ][а-яё]*)? +[А-ЯЁ][а-яё]* +[А-ЯЁ][а-яё]*\b)",
        "Телефон": r"(\+?\d?[ -]*\(?\d{3}\)?[ -]*\d{3}[ -]*\d{2}[ -]*\d{2})",
        "Email": r"(\b[\w\.]+[^.]@[^.]\w+\.\w{2,}\b)",
        "Город": r"\b(?:Город|город|Гор.|гор.|Г.|г.)\b[:-]? ?([А-ЯЁ][а-яё]+([ -]*[а-яё]+)?([ -]*[А-ЯЁ][а-яё]+)?)",
        "Дата рождения": r"(?:Дата рождения)?:? ?(\d\d.\d\d.\d\d\d\d)",
        "Вакансия": r"(?:Должность|Вакансия|Позиция):? *[\n]*([0-9 \/A-Za-z\-А-ЯЁа-яё\(\)]*)",
        "Зарплата": r"((от|От|до|До)?\s*[\d\s.]+\s*(руб(?:лей)?|евро|доллар(?:ов)?))",
        "Опыт работы": r"(?:Опыт работы[ :]?)([\s\S]*?)(?:Достижения|Образование|Навыки|\Z)",
        "Образование": r"(?:Образование[ :]?)([\s\S]*?)(?:Достижения|Опыт работы|Навыки|\Z)",
        "Навыки": r"(?:Навыки[ :]?)([\s\S]*?)(?:Достижения|Опыт работы|Образование|\Z)",
    }

    # ===============================================================================================================

    # Шаблон для парсинга опыта работы
    _expirience_date_pattern = r"(?:\w+\s+\d{4}|\d{2}\.\d{4}|настоящее\s+время)"

    # Именованные группы для опыта работы
    _expirience_groups = ["company", "position", "start", "end"]

    # ===============================================================================================================

    # Шаблон для парсинга полей образования
    _education_period_pattern = r"\((\d{4})(?:\s*—\s*(\d{4}|настоящее время))?\)"

    # Именованные группы для образования
    _education_groups = ["institution", "level", "major", "start_year", "end_year"]

    # ===============================================================================================================

    _applicant_map = {
        "ФИО": "full_name",
        "Телефон": "phone",
        "Email": "email",
        "Город": "city",
        "Дата рождения": "birthday",
    }

    _resume_map = {
        "Вакансия": "vacancy",
        "Зарплата": "salary",
        "Дополнительная информация": "additional_info",
    }

    # Словарь месяцев
    _months_ru = {
        "янв": 1,
        "фев": 2,
        "март": 3,
        "апр": 4,
        "ма": 5,
        "июн": 6,
        "июл": 7,
        "авг": 8,
        "сент": 9,
        "окт": 10,
        "ноябр": 11,
        "декабр": 12,
    }

    # Ключевые слова, которые нужно будет убрать из текста после парсинга.
    _keywords = [
        "ФИО",
        "Телефон",
        "Email",
        "Город",
        "Дата рождения",
        "Вакансия",
        "Зарплата",
        "Опыт работы",
        "Образование",
        "Навыки",
        "Резюме",
        "Имя",
        "Номер телефона",
        "Номер",
        "Электронная почта",
        "Должность",
        "Позиция",
        "Родился",
        "родился",
        "рублей",
        "евро",
        "долларов",
        "на руки",
        "Дополнительная информация",
        "Россия",
        "Желаемый уровень заработной платы",
        "Контактная информация",
    ]

    # Символы, которые нужно убрать слева и справа от основного текста.
    _char_to_strip = "\n\t :,()."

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

    # ===============================================================================================================

    def extract_by_pattern(
        self, pattern: str, text: str, groups: Optional[list[int] | list[str]] = None
    ) -> str:
        """Парсинг конкретного поля по шаблону регулярного выражения.
        Вернёт пустую строку, если нет совпадений.

        Args:
            pattern (str): Шаблон регулярного выражения.
            text (str): Текст, по которому производится парсинг.
            groups (Optional[list[int]] = None): Список выводимых групп в регулярном выражении.
        Returns:
            str: Текст, извлеченный из файла.
        """

        match = re.search(pattern, text)

        if not match:
            return ""

        if groups:
            parts = []
            for g in groups:
                try:
                    part = match.group(g)
                    if part:
                        parts.append(part.strip())
                except (IndexError, KeyError):
                    continue
            return " ".join(parts).strip()
        else:
            return match.group(1).strip()

    def extract_additional_data(self, text: str, intermediate_parse: dict) -> str:
        """Парсит дополнительную информацию на основе готового парсинга основных полей.

        Args:
            text (str): Текст документа, который нужно распарсить.
            intermediate_parse (dict): Словарь с результатами парсинга основных полей.

        Returns:
            str: Текст поля "Дополнительная информация".
        """

        for field in self._priority:
            parsed_field = intermediate_parse.get(field, "")
            text = text.replace(parsed_field, "")

        for word in self._keywords:
            text = text.replace(word, "")

        if text.endswith("."):
            text = text.strip(self._char_to_strip) + "."
        else:
            text = text.strip(self._char_to_strip)

        additional_data = re.sub(
            r"\n[^A-Za-zА-ЯЁа-яё0-9]*\n", "\n", text
        )  # Убираем мусорные куски строк без букв и цифр

        return additional_data

    def extract_all(self, text: str) -> dict[str]:
        """Парсинг файла по всем полям целиком. Возвращает словарь с найденными по шаблонам значениями.

        Args:
            text (str): Текст документа, который нужно распарсить.
        Returns:
            dict: Словарь с результатами парсинга.
        """

        dict_parse = {}

        for field, pattern in self._dict_re_templates.items():
            dict_parse[field] = self.extract_by_pattern(pattern, text)
            if not dict_parse[field]:
                # logger
                logger.warning(
                    f"При парсинге поле '{field}' оказалось пустым. Проверьте файл и шаблон регулярного выражения."
                )

        dict_parse["Дополнительная информация"] = self.extract_additional_data(
            text, dict_parse
        )
        if not dict_parse["Дополнительная информация"]:
            # logger
            logger.warning(
                "При парсинге поле 'Дополнительная информация' оказалось пустым. Проверьте файл и шаблон регулярного выражения."
            )

        return dict_parse

    # ===============================================================================================================

    @staticmethod
    def mapper(data_dict: dict, map_dict: dict):
        """Утилита для изменения названий ключей словарей."""
        db_data = {map_dict.get(k): v for k, v in data_dict.items()}
        return db_data

    def split_dict(self, d: dict) -> dict[dict]:
        """Разделяет результат парсинга на несколько словарей
        для Pydantic-моделей."""

        extractor = Extractor()
        _data_dict = {}

        _applicant_keys = ["ФИО", "Телефон", "Email", "Город", "Дата рождения"]
        _resume_keys = ["Вакансия", "Зарплата", "Дополнительная информация"]

        applicant = {k: d.get(k) for k in _applicant_keys}
        resume = {k: d.get(k) for k in _resume_keys}

        applicant = self.mapper(applicant, self._applicant_map)
        resume = self.mapper(resume, self._resume_map)

        education_list = extractor.extract_education_blocks(d.get("Образование"))
        experience_list = extractor.extract_experience_blocks(d.get("Опыт работы"))
        skill_list = extractor.extract_skills(d.get("Навыки"))

        _data_dict["applicant"] = applicant
        _data_dict["resume"] = resume
        _data_dict["education_list"] = education_list
        _data_dict["experience_list"] = experience_list
        _data_dict["skill_list"] = skill_list

        return _data_dict

    def _prettify_date(self, text: str) -> date | None:
        """Унификация формата даты."""

        text = text.strip().lower()

        if "настоящее время" in text:
            return None

        # Формат "Май 2019"
        match = re.match(r"([а-яё]+)\s+(\d{4})", text)
        if match:
            month_name, year = match.groups()
            for key, m in self._months_ru.items():
                if month_name.startswith(key):
                    date_obj = date(int(year), m, 1)
                    return date_obj.isoformat()

        # Формат "05.2019"
        match = re.match(r"(\d{2})\.(\d{4})", text)
        if match:
            month, year = match.groups()
            date_obj = date(int(year), int(month), 1)
            return date_obj.isoformat()

        # Только год
        match = re.match(r"(\d{4})", text)
        if match:
            year = match.group(1)
            date_obj = date(int(year), 1, 1)
            return date_obj.isoformat()

        return None

    def extract_experience_blocks(self, text: str) -> List[Dict[str, str]]:
        """
        Разбирает текст опыта работы на блоки.
        Берёт только company, position, start, end.
        """
        lines = text.splitlines()
        results = []

        # Паттерн для строки с периодом работы
        date_re = re.compile(
            rf"({self._expirience_date_pattern})\s*[-–—]\s*({self._expirience_date_pattern})",
            re.IGNORECASE,
        )

        for i, line in enumerate(lines):
            match = date_re.search(line)
            if match:
                start_date = self._prettify_date(match.group(1).strip())
                end_date = self._prettify_date(match.group(2).strip())

                # --- Вариант 1: компания - должность в одной строке ---
                company_position_line = lines[i - 1].strip()
                if (
                    "-" in company_position_line
                    or "–" in company_position_line
                    or "—" in company_position_line
                ):
                    parts = re.split(r"\s*[-–—]\s*", company_position_line, maxsplit=1)
                    company = parts[0].strip()
                    position = parts[1].strip()

                # --- Вариант 2: компания на строку выше, должность на строку выше даты ---
                else:
                    company = lines[i - 2].strip()
                    position = lines[i - 1].strip()

                results.append(
                    {
                        "company": company,
                        "position": position,
                        "start_date": start_date,
                        "end_date": end_date,
                    }
                )

        return results

    def extract_education_blocks(self, text: str) -> List[Dict[str, str]]:
        """
        Разбирает текст образования на блоки.
        Берёт только institution, level, major, start_year, end_year.
        """
        lines = text.splitlines()
        results = []

        for i, line in enumerate(lines):
            match = re.search(self._education_period_pattern, line)
            if match and i > 0:
                period = match.group(0).strip("()").strip()
                years = re.findall(r"\d{4}", period)
                start_year = years[0] if years else None
                end_year = years[1] if len(years) > 1 else None

                institution_line = lines[i - 1].strip()

                # Оставляем строку до скобок
                before_period = line[: match.start()].strip()

                if "," in before_period:
                    level, major = [p.strip() for p in before_period.split(",", 1)]
                else:
                    level, major = "", before_period  # курс или программа без уровня

                block = {group: "" for group in self._education_groups}
                block.update(
                    {
                        "institution": institution_line,
                        "level": level,
                        "major": major,
                        "start_year": start_year,
                        "end_year": end_year,
                    }
                )
                results.append(block)

        return results

    def extract_skills(self, text: str) -> list[str]:
        """Разбирает текст навыков"""
        skill_list = [s.strip() for s in text.split("\n") if s.strip()]
        return skill_list


if __name__ == "__main__":
    parser_data = {
        "ФИО": "Зайцева Татьяна Максимовна",
        "Телефон": "+7 (920) 456-78-90",
        "Email": "t.zaytseva.job@gmail.com",
        "Город": "Воронеж",
        "Дата рождения": "12.11.1992",
        "Вакансия": "Маркетолог",
        "Зарплата": "80 000 рублей",
        "Опыт работы": 'ООО "АвтоматизацияПродаж" — Email-маркетолог\nМай 2019 — настоящее время\n Настройка цепочек писем\n А/В тестирование тем и контента\n Анализ метрик открытий/кликов\n\nООО "ИнтернетМагазин" — Маркетолог\nОктябрь 2016 — Апрель 2019\n Ведение CRM-рассылок\n Создание контента для писем\n Сегментация баз',
        "Образование": 'Воронежский государственный университет\nБакалавр, Реклама (2010 — 2014)\nОнлайн-школа Emailcraft\nКурс "Профессия email-маркетолог" (2018)',
        "Навыки": "MailChimp\n SendPulse\n Unisender\n HTML/CSS (базовый)\n Копирайтинг для рассылок",
        "Дополнительная информация": "О себе:\n-маркетолог с экспертизой в автоматизации рассылок. Повысила конверсию писем на 25-40%. К командировкам не готова",
    }

    extractor = Extractor()
    add = extractor.split_dict(parser_data)

    # a, b, c, d, e = add
    # pprint(b.get("additional_info"))

    pprint(add)
