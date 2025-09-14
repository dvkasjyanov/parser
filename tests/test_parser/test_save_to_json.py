import pytest

from parser.parser import Parser
from tests.helpers import MockConfig


@pytest.mark.parametrize(
    "filename, data_dict, valid",
    [
        ("its_me.json", {"name": "Dan", "age": "23"}, True),
        ("info_ru.json", {"Имя": "Даниил", "Дата рождения": "22.05.2002"}, True),
        ("/non_existing_dir/bad_file.json", {"first": 1, "second": 2}, False),
    ],
)
def test_save_to_json(tmp_path: str, filename: str, data_dict: dict, valid: bool):
    json_file = tmp_path / filename

    config = MockConfig()
    parser = Parser(config)

    if valid:
        parser._save_to_json(json_file, data_dict)

        assert json_file.parent.exists()
        assert json_file.exists(), "JSON-файл не был создан."
        assert json_file.name == filename
    else:
        with pytest.raises(FileNotFoundError):
            parser._save_to_json(json_file, data_dict)
