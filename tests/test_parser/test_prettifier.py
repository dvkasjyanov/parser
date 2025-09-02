from datetime import date, datetime
from typing import Optional
import pytest

from parser.prettifier import Prettifier


@pytest.mark.parametrize(
    "date_str, date_valid",
    [
        ("Май 2002", date(2002, 5, 1)),
        ("2002", date(2002, 1, 1)),
        ("12.08.2003", date(2003, 8, 12)),
        ("настоящее время", None),
        (None, None),
    ],
)
def test_prettify_date_valid(date_str: str, date_valid: Optional[date | int]):
    pretty = Prettifier()

    assert pretty._prettify_date(date_str) == date_valid


def test_prettify_error():
    pretty = Prettifier()
    with pytest.raises(ValueError, match="Неизвестный формат даты: invalid string"):
        pretty._prettify_date("invalid string")
