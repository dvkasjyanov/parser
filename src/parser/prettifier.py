from datetime import date, datetime


class Prettifier:

    def __init__(self):  # pragma: no cover
        self.months = {
            "январь": 1,
            "февраль": 2,
            "март": 3,
            "апрель": 4,
            "май": 5,
            "июнь": 6,
            "июль": 7,
            "август": 8,
            "сентябрь": 9,
            "октябрь": 10,
            "ноябрь": 11,
            "декабрь": 12,
        }

    def _prettify_date(self, date_str: str):
        """
        Валидирует даты и приводит их к необходимому формату.datetime

        '2002' -> 2002 (int)
        'Май 2025' -> 01.05.2025 (date)
        '22.05.2002' -> 22.05.2002 (date)
        """

        if not date_str:
            return None

        date_str = date_str.strip().lower()

        if date_str == "настоящее время":
            return None

        # Только год
        if date_str.isdigit() and len(date_str) == 4:
            return date(int(date_str), 1, 1)

        # dd.mm.yyyy
        try:
            return datetime.strptime(date_str, "%d.%m.%Y").date()
        except ValueError:
            pass

        # Случай 3: месяц + год
        parts = date_str.split()
        if len(parts) == 2:
            month_str, year_str = parts
            month = self.months.get(month_str)
            if month and year_str.isdigit():
                return date(int(year_str), month, 1)

        raise ValueError(f"Неизвестный формат даты: {date_str}")
