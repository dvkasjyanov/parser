from datetime import date
from pprint import pprint
import re
from typing import Dict, List, NamedTuple
from loguru import logger


class ReInfo(NamedTuple):
    """
    RegEx Borodin-style :)
    Вспомогательный класс для организации информации об искомых полях.

    templates:
        Список регулярных выражений.
        Позволяет учитывать различные шаблоны резюме.

    block:
        Часть текста, в котором будет производится поиск.
        По умолчанию - весь текст.
        Позволяет локализовать поиск.

    all_entries:
        Все вхождения (True), либо одно (False).
        По умолчанию - только одно.

    multi_fields:
        Вернётся одно значение (False) или список словарей (True).
        По умолчанию - одно значение.
    """

    templates: List[str]
    block: str = r"(?P<content>[\s\S]*)"
    all_entries: bool = False
    multi_fields: bool = False


class Extractor:
    """Достаёт информацию из текста по шаблонам регулярных выражений."""

    # Шаблоны для парсинга.
    _dict_re_templates = {
        "full_name": ReInfo(
            templates=[
                r"(?P<full_name>(\b[А-ЯЁ][а-яё]*)? +[А-ЯЁ][а-яё]* +[А-ЯЁ][а-яё]*\b)"
            ]
        ),
        "phone": ReInfo(
            templates=[
                r"(?P<phone>\+?\d?[ -]*\(?\d{3}\)?[ -]*\d{3}[ -]*\d{2}[ -]*\d{2})"
            ]
        ),
        "email": ReInfo(templates=[r"(?P<email>\b[\w\.]+[^.]@[^.]\w+\.\w{2,}\b)"]),
        "city": ReInfo(
            templates=[
                r"\b(?:Город|город|Гор.|гор.|Г.|г.)\b[:-]? ?(?P<city>[А-ЯЁ][а-яё]+([ -]*[а-яё]+)?([ -]*[А-ЯЁ][а-яё]+)?)"
            ]
        ),
        "birthday": ReInfo(
            templates=[r"(?:Дата рождения)?:? ?(?P<birthday>\d\d.\d\d.\d\d\d\d)"]
        ),
        "vacancy": ReInfo(
            templates=[
                r"(?:Должность|Вакансия|Позиция):? *[\n]*(?P<vacancy>[0-9 \/A-Za-z\-А-ЯЁа-яё\(\)]*)"
            ]
        ),
        "salary": ReInfo(templates=[r"(?P<salary>[\d .]*)?рублей"]),
        "additional_info": ReInfo(
            templates=[
                r"Цель[ :$]*(?P<additional_info>[\s\S]*?)(Достижения|Опыт работы|Навыки|Дополнительная информация|О себе|\Z)",
                r"О себе[ :$]*(?P<additional_info>[\s\S]*?)(Достижения|Опыт работы|Навыки|Дополнительная информация|Цель|\Z)",
                r"Дополнительная информация[ :$]*(?P<additional_info>[\s\S]*?)(Достижения|Опыт работы|Навыки|О себе|Цель|\Z)",
            ],
            all_entries=True,
        ),
        "experience": ReInfo(
            templates=[
                r"(?P<company>[\w \-\"\(\)]*) — (?P<position>[\w \-\"\(\)]*)\n(?P<start_date>[\d\w ]*) — (?P<end_date>[\d\w ]*)",
                r"(?P<company>[\w \-\"\(\)]*)\n(?P<position>[\w \-\"\(\)]*)\n(?P<start_date>[\d\w ]*) — (?P<end_date>[\d\w ]*)",
                r"(?P<position>[\w \-\"\(\)]*)\n(?P<company>[\w \-\"\(\)]*),[ \w]*\n(?P<start_date>[\d\w ]*) — (?P<end_date>[\d\w ]*)",
                r"(?P<position>[\w \-\"\(\)]*)\n(?P<company>[\w \-\"\(\)]*), *(?P<start_date>[\d\w ]*)\–(?P<end_date>[\d\w ]*)",
            ],
            block=r"Опыт работы[ :]*(?P<content>[\s\S]*?)(Достижения|Образование|Навыки|Дополнительная информация|О себе|\Z)",
            all_entries=True,
            multi_fields=True,
        ),
        "education": ReInfo(
            templates=[
                r"(?P<institution>[\w \-\"\(\)\,]*)\n(?P<level>[\w \-]*), (?P<major>[\w \-\"]*) \((?P<start_year>[\d]*) — (?P<end_year>[\d]*)\)",
                r"(?P<institution>[\w \-\"\(\)\,]*)\n(?P<level>[\w \-]*), (?P<major>[\w \-\"]*)\n(?P<start_year>[\d]*) — (?P<end_year>[\d]*)",
                r"(?P<institution>[\w \-\"\(\)\,]*)\n(?P<major>[\w \-\"]*)\((?P<start_year>[\d]*)\)",
                r"(?P<major>[\w \-\"]*)\n(?P<institution>[\w \-\"\(\)\,]*)\, (?P<start_year>[\d]*)\–(?P<end_year>[\d]*)",
                r"(?P<institution>[\w \-\"\(\)\,]*)\n(?P<end_year>[\d]*) г\.",
            ],
            block=r"Образование[ :$]*(?P<content>[\s\S]*?)(Достижения|Опыт работы|Навыки|Дополнительная информация|О себе|\Z)",
            all_entries=True,
            multi_fields=True,
        ),
        "skill": ReInfo(
            templates=[r"[·•]*(?P<name>[\w\.\/\(\) \-—\:]*)(\n|, )"],
            block=r"Навыки[ :$]*(?P<content>[\s\S]*?)(Достижения|Опыт работы|Образование|Дополнительная информация|О себе|\Z)",
            all_entries=True,
            multi_fields=True,
        ),
    }

    def extract_re_info(self, re_info: ReInfo, text: str) -> List[Dict[str, str]] | str:
        """Вытаскивает из строки подстроку, которая подходит под данные, указанные в re_info.

        Args:
            re_info (ReInfo): Информация об искомом поле в виде набора регулярных выражений.
            text (str): Строка в которой ищем подстроку.
        Returns:
            List[Dict] | str:
            - Список словарей для experience/education/skill,
            - Строка для additional_info и остальных полей.
        """

        if not (block := re.search(re_info.block, text)):
            return
        block = block["content"].strip()

        if re_info.all_entries:
            matches = [
                {
                    k: v.strip() if isinstance(v, str) else v
                    for k, v in m.groupdict().items()
                }
                for t in re_info.templates
                for m in re.finditer(t, block)
            ]

            if re_info.multi_fields:
                return matches

            else:  # Для additional_info -> собрать строку
                contents = [
                    m.get("additional_info").strip()
                    for m in matches
                    if "additional_info" in m
                ]
                return " ".join(filter(None, contents)) if contents else None

        for t in re_info.templates:
            match = re.search(t, block)
            if match:
                gd = {
                    k: v.strip() if isinstance(v, str) else v
                    for k, v in match.groupdict().items()
                }
                return next(iter(gd.values()))

    def build_data_dict(self, data_str: str) -> dict:
        """Выгрузить необходимые данные из строки в словарь. Если данных нет, значение - ''.
        В функции происходит очистка skill от словарей с пустыми значениями.

        Args:
            data_str (str): Исходный текст.
        Returns:
            dict: Словарь с данными.
        """

        d = {
            attribute: self.extract_re_info(re_info, data_str)
            for attribute, re_info in self._dict_re_templates.items()
        }

        if "skill" in d and isinstance(d["skill"], list):
            d["skill"] = [s for s in d["skill"] if s.get("name", "").strip()]

        return d

    # ===============================================================================================================

    # # Словарь месяцев
    # _months_ru = {
    #     "янв": 1,
    #     "фев": 2,
    #     "март": 3,
    #     "апр": 4,
    #     "ма": 5,
    #     "июн": 6,
    #     "июл": 7,
    #     "авг": 8,
    #     "сент": 9,
    #     "окт": 10,
    #     "ноябр": 11,
    #     "декабр": 12,
    # }

    # def _prettify_date(self, text: str) -> date | None:  # pragma: no cover
    #     """Унификация формата даты."""

    #     text = text.strip().lower()

    #     # Формат "Май 2019"
    #     match = re.match(r"([а-яё]+)\s+(\d{4})", text)
    #     if match:
    #         month_name, year = match.groups()
    #         for key, m in self._months_ru.items():
    #             if month_name.startswith(key):
    #                 date_obj = date(int(year), m, 1)
    #                 return date_obj.isoformat()

    #     # Формат "05.2019"
    #     match = re.match(r"(\d{2})\.(\d{4})", text)
    #     if match:
    #         month, year = match.groups()
    #         date_obj = date(int(year), int(month), 1)
    #         return date_obj.isoformat()

    #     # Только год
    #     match = re.match(r"(\d{4})", text)
    #     if match:
    #         year = match.group(1)
    #         date_obj = date(int(year), 1, 1)
    #         return date_obj.isoformat()

    #     return None


if __name__ == "__main__":
    extractor = Extractor()
    text = 'Соколова Анна Дмитриевна\nТелефон: +7 (905) 678-90-12\nEmail: anna.sokolova@email.com\nГород: Нижний Новгород, Россия\nДата рождения: 30.12.1993\nВакансия: Маркетолог\nЖелаемый уровень заработной платы: 85 000 рублей (на руки)\nО себе:\nКреативная и инициативная, умею разрабатывать и реализовывать маркетинговые стратегии. Опыт работы в маркетинге более 5 лет. К командировкам не готова.\nОпыт работы:\nООО "МаркетПро" — Маркетолог\nФевраль 2020 — настоящее время\nРазработка и проведение рекламных кампаний\nАнализ рынка и конкурентов\nSMM и контент-маркетинг\nООО "РекламаПлюс" — Ассистент маркетолога\nМарт 2017 — Январь 2020\nПодготовка рекламных материалов\nВедение социальных сетей\nАналитика эффективности рекламы\nОбразование:\nНижегородский государственный университет им. Лобачевского\nБакалавр, Реклама и связи с общественностью (2011 — 2015)\nНижегородский институт бизнеса\nПрофессиональная переподготовка, Интернет-маркетинг (2016 — 2017)\nНавыки:\nSMM\nКонтент-маркетинг\nАналитика\nPhotoshop, Illustrator\n\n'
    pprint(extractor.build_data_dict(text))
