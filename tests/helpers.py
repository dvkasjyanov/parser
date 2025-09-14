import fitz
import pytest

from io import BytesIO
from typing import Callable, List, Any, Dict, NamedTuple
from docx import Document

from source.base import BaseSource


BasicTestCase = NamedTuple(
    "BasicTestCase",
    [("value", Any), ("result", Any), ("exception", Exception | None), ("name", str)],
)


def case_names(cases: List[Any]) -> List[str]:
    """Получить названия всех кейсов.

    Args:
        cases (List[BasicTestCase]): Список кейсов.add()

    Returns:
        List[str]: Список имён.
    """
    return [case.name for case in cases]


def change_data(source: Dict[str, Any], **kwargs: Any) -> Dict[str, Any]:
    """Изменить данные для тестов, модифицируя имеющиеся данные.

    Args:
        source (Dict[str, Any]): Исходные данные.

    Kwargs:
        "Новые данные. в формате <название_раздела=новое_значение_раздела>."

    Returns:
        Dict[str, Any]: Созданные данные.
    """
    res = source.copy()
    for k, v in kwargs.items():
        res[k] = v
    return res


def create_object(tc: BasicTestCase, object_class: Callable) -> Any:
    """Простая проверка создания объекта.

    Args:
        tc (BasicTestCase): Данные для проверки.
        object_class (Callable): Класс, из которого надо создать объект.

    Returns:
        Callable: Созданный объект
    """
    instance = None
    if tc.exception is not None:
        with pytest.raises(tc.exception):
            object_class(**tc.value)
    else:
        if tc.result is None:
            assert object_class(**tc.value)
        else:
            instance = object_class(**tc.value)

    return instance


def str_to_bool(val: str | None, default: bool = False) -> bool:
    """
    Проверка значения строки на истину.

    Args:
        val (str|None): строка для проверки
        default (bool): значение по умолчанию
    Returns:
        bool: true если значение строки [1|true|yes].
    Raises:
        AttributeError: Если ошибка при получении значений.

    """
    try:
        if isinstance(val, str):
            return val.lower() in ["1", "true", "yes"]
        else:
            return default
    except AttributeError:
        return default


class MockConfig:
    def __init__(self):
        self.source_type = "test_source"
        self.processing_mode = "files"
        self.save_regime = "test_regime"

        self.input_dir = "/tmp/input"
        self.test_data_dir = "data/test_data"
        self.output_dir = "/tmp/output"

        self.log_dir = "/tmp/logs"
        self.log_file = "app.log"
        self.log_test_file = "test.log"
        self.log_level = "DEBUG"
        self.log_format = "%(levelname)s:%(message)s"

        self.mail_host = "imap.test.com"
        self.mail_username = "user@test.com"
        self.mail_password = "qwerty123"

        self.tg_session_name = "session_name"
        self.tg_api_id = 123456
        self.tg_api_hash = "api_hash_value"
        self.tg_target = "test_channel"
        self.tg_phone = "88005553535"

        # Параметры LLM
        self.nn_api_key = None
        self.nn_base_url = None
        self.nn_model_name = None

    


class DummySource(BaseSource):
    """Тестовый класс для проверки методов класса BaseSource.

    Т.к. класс BaseSource является абстрактным, то нет возможности создавать его экземпляры напрямую.
    DummySource решает эту проблему."""

    def __init__(self, config, files):
        super().__init__(config)
        self._files = files

    def get_files_from_source(self):
        yield from self._files


def generate_docx_bytes(text="whatever\nswag"):
    doc = Document()
    doc.add_paragraph(text)
    bio = BytesIO()
    doc.save(bio)
    return bio.getvalue()


def generate_pdf_bytes(text="whatever\nswag"):
    pdf = fitz.open()
    page = pdf.new_page()
    page.insert_text((50, 50), text)

    buffer = BytesIO()
    pdf.save(buffer)
    return buffer.getvalue()


from io import BytesIO
from zipfile import ZipFile


def create_zip_binary(files: dict[str, bytes]) -> bytes:
    buffer = BytesIO()
    with ZipFile(buffer, "w") as zip_file:
        for filename, content in files.items():
            zip_file.writestr(filename, content)
    return buffer.getvalue()


def create_dummy_files():
    return [
        ("file1.docx", b"Foo\nBar"),
        ("file2.pdf", b"Fuz\nRo\nDah"),
        (
            "archive.zip",
            create_zip_binary(
                {"file1.docx": b"Foo\nBar", "file2.pdf": b"Fuz\nRo\nDah"}
            ),
        ),
    ]
