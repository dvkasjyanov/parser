import pytest

from src.extractor.extractor import Extractor


@pytest.mark.parametrize(
    "pattern, text, expected_text", 
    [
        (r'((\b[A-Z][a-z]*)? +[A-Z][a-z]* +[A-Z][a-z]*\b)', "Hi, my name is, chka-chka, Slim Shady.", "Slim Shady"),
        (r'(\+?\d?[ -]*\(?\d{3}\)?[ -]*\d{3}[ -]*\d{2}[ -]*\d{2})', "Мой номер 8 800 555- 35 -35", "8 800 555- 35 -35"),
        (r'(?:Дата рождения)?:? ?(\d\d.?\d\d.?\d\d\d\d)', "Я 666.66 родился 22.05.2002 года", "22.05.2002"),
        (r'([\d \.]+)(?:рублей|евро|долларов)', "абвгдеёжз", "")
    ],
)
def test_extract_by_pattern(pattern, text, expected_text):
    extractor = Extractor()
    assert extractor.extract_by_pattern(pattern, text) == expected_text


def test_extract_by_pattern_with_groups():
    extractor = Extractor()
    text = "Имя: Иван Фамилия: Иванов Отчество: Иванович"
    pattern = r"Имя:\s+(\w+)\s+Фамилия:\s+(\w+)\s+Отчество:\s+(\w+)"
    result = extractor.extract_by_pattern(pattern, text, groups=[1, 3])
    assert result == "Иван Иванович"


def test_extract_by_pattern_with_index_error():
    extractor = Extractor()
    text = "Имя: Иван Фамилия: Иванов"
    pattern = r"Имя:\s+(\w+)\s+Фамилия:\s+(\w+)"
    result = extractor.extract_by_pattern(pattern, text, groups=[1, 2, 3])
    assert result == "Иван Иванов"