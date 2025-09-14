import inspect
import os
import sys
import pytest


from helpers import str_to_bool
from utils.singleton import Singleton


current_dir = os.path.dirname(os.path.abspath(inspect.getfile(inspect.currentframe())))  # type: ignore
parent_dir = os.path.dirname(current_dir)  # type: ignore
sys.path.insert(0, parent_dir)  # type: ignore
sys.path.append("./src")

def pytest_addoption(parser: pytest.Parser):
    parser.addoption(
        "--debug_only",
        action="store_true",
        help="run the tests only in case of debug_only option enabled"
        "(marked with marker @pytest.mark.debug_only)",
    )


def pytest_runtest_setup(item: pytest.Item):
    # Запускать тесты в режиме локальной отладки
    run_debug = str_to_bool(os.environ.get("LOCAL_DEBUG", ""))
    if not run_debug and "debug_only" in item.keywords:
        pytest.skip(f"{item.name}. Запуск теста только в режиме локальной отладки.")


@pytest.fixture
def test_root_folder():
    """
    Абсолютный путь к корню тестов
    tests/conftest.py -> tests/
    """

    return os.path.dirname(os.path.abspath(__file__))


@pytest.fixture
def root_folder(test_root_folder: str) -> str:
    """Определение корня проекта.

    Returns:
        str: Абсолютный путь к корню проекта.
    """

    return os.path.dirname(test_root_folder)


@pytest.fixture
def test_data_dir(root_folder: str) -> str:
    """Определяет директорию с тестовыми данными.
    
    Returns:
        str: Абсолютный путь к корню тестовых данных.
    """
    
    return os.path.join(root_folder, "data/test_data")


@pytest.fixture
def writer():
    def w(message):
        w.written.append(message)

    w.written = []
    w.read = lambda: "".join(w.written)
    w.clear = lambda: w.written.clear()

    return w


#--------------------------------------------------------------------------------------------------------------


@pytest.fixture
def temp_input_dir_valid(tmp_path):
    '''Временная папка с корректными тестовыми данными.'''
    pdf_file = tmp_path / "test_case_1.pdf"
    pdf_file.write_bytes(b"%PDF-1.4 test")

    docx_file = tmp_path / "test_case_2.docx"
    docx_file.write_bytes(b"PK\x03\x04 test")

    return tmp_path


@pytest.fixture
def temp_input_dir_invalid(tmp_path):
    '''Временная папка с некорректными тестовыми данными.'''

    txt_file = tmp_path / "bad_ext.txt"
    txt_file.write_text("Should not be read")

    doc_file = tmp_path / "bad_ext.doc"
    doc_file.write_bytes("Should not be read")

    return tmp_path


@pytest.fixture
def reset_singleton_instances(autouse=True):
    Singleton._instances.clear()
