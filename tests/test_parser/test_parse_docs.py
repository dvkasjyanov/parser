import os
from types import SimpleNamespace
import pytest
from unittest.mock import MagicMock, patch, ANY
from parser.parser import DB_Entity, Parser
from tests.helpers import MockConfig
from typing import List, NamedTuple, Tuple



@pytest.fixture
def parser_instance():
    return Parser(MockConfig())


# def test_save_to_db_success(parser_instance):
#     # Заглушка _split_dict → возвращает DB_Entity
#     parser_instance._split_dict = lambda x: DB_Entity(
#         applicant={"full_name": "Dan", "city": "Amsterdam", "birthday": "2000-01-01"},
#         resume={"vacancy": "Dev", "salary": 1000, "additional_info": None},
#         education_list=[{"degree": "BSc", "start_year": "2015", "end_year": "2019"}],
#         experience_list=[{"company": "X", "start_date": "2020-01-01", "end_date": None}],
#         skill_list=[{"name": "Python"}],
#     )

#     mock_db = MagicMock()
#     mock_db.conn = MagicMock()
#     mock_db.get_reference_id.return_value = 42  # важно, чтобы вернулось число
#     mock_db.insert.return_value = 123           # чтобы insert возвращал id

#     with patch("parser.parser.Database", return_value=mock_db):
#         parser_instance._save_to_db("file.docx", {"dummy": "data"}, "resume text")

#     # Проверяем, что insert хотя бы раз вызывался
#     assert mock_db.insert.call_count > 0
#     # Проверяем, что commit был вызван
#     assert mock_db.conn.commit.called


def test_save_to_db_failure(parser_instance):
    parser_instance._split_dict = lambda x: DB_Entity(
        applicant={"full_name": "Dan", "city": "Amsterdam", "birthday": "2000-01-01"},
        resume={"vacancy": "Dev", "salary": 1000, "additional_info": None},
        education_list=[],
        experience_list=[],
        skill_list=[],
    )

    mock_db = MagicMock()
    mock_db.conn = MagicMock()
    mock_db.insert.side_effect = Exception("DB error")

    with patch("parser.parser.Database", return_value=mock_db):
        parser_instance._save_to_db("file.docx", {"dummy": "data"}, "resume text")

    assert mock_db.conn.rollback.called



def test_parse_docs(monkeypatch):
    config = MockConfig()
    parser = Parser(config)

    # Мокаем источник файлов
    dummy_files = [("file1.txt", b"content"), ("file2.txt", b"content")]
    class DummySource:
        def get_files_from_source(self):
            for f in dummy_files:
                yield f
    monkeypatch.setattr("parser.parser.get_source_from_config", lambda cfg: DummySource())

    # Мокаем Reader и Extractor
    monkeypatch.setattr("parser.parser.Reader", lambda: SimpleNamespace(read_file=lambda f, b: "text"))
    monkeypatch.setattr("parser.parser.Extractor", lambda: SimpleNamespace(build_data_dict=lambda t: {"dummy": "data"}))

    # Мокаем стратегию сохранения
    parser.save = MagicMock()

    parser.parse_docs()

    assert parser.processed_files == 2
    assert parser.failed_files == 0
    assert parser.total_files == 2
    assert parser.save.call_count == 2

    
def test_split_dict():
    parser = Parser(MockConfig())
    data = {
        "full_name": "Dan",
        "phone": "123",
        "email": "dan@test.com",
        "city": "Amsterdam",
        "birthday": "2000-01-01",
        "vacancy": "Dev",
        "salary": "1000",
        "additional_info": "None",
        "education": [{"degree": "BSc"}],
        "experience": [{"company": "X", "start_date": "2020-01-01"}],
        "skill": [{"name": "Python"}]
    }

    result = parser._split_dict(data)

    assert result.applicant["full_name"] == "Dan"
    assert result.resume["vacancy"] == "Dev"
    assert result.education_list == [{"degree": "BSc"}]
    assert result.experience_list[0]["company"] == "X"
    assert result.skill_list[0]["name"] == "Python"
