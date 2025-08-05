import pytest

from parser.parser import Parser
from tests.helpers import MockConfig


@pytest.mark.parametrize(
        "data_dict, filename, valid", 
        [
            ({'name': 'Dan', 'age': '23'}, 'its_me.json', True),
            ({'Имя': 'Даниил', 'Дата рождения': '22.05.2002'}, 'info_ru.json', True),
            ({'first': 1, 'second': 2}, '/non_existing_dir/bad_file.json', False),
        ]
    )
def test_save_to_json(tmp_path: str, data_dict: dict, filename: str, valid: bool):
    json_file = tmp_path / filename

    config = MockConfig()
    parser = Parser(config)
    # TODO: Создавать отдельный тестовый экземпляр класса

    if valid:
        parser.save_to_json(data_dict, json_file)
        
        assert json_file.parent.exists()
        assert json_file.exists(), "JSON-файл не был создан."
        assert json_file.name == filename
    else:
        with pytest.raises(FileNotFoundError):
            parser.save_to_json(data_dict, json_file)