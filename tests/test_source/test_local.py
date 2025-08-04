import pytest
from examples.w4classes.singleton import Singleton
from source.local import LocalSource
from utils.config import Config
from utils.custom_exceptions import UnsupportedFileTypeError


def test_get_files_valid(monkeypatch, temp_input_dir_valid):
    Singleton._instances.pop(Config, None)

    monkeypatch.setenv("INPUT_DIR", str(temp_input_dir_valid))

    src = LocalSource()
    files = list(src.get_files())

    filenames = [name for name, _ in files]
    assert "test_case_1.pdf" in filenames
    assert "test_case_2.docx" in filenames
    assert len(files) == 2


# def test_get_files_invalid(monkeypatch, temp_input_dir_invalid):
#     Singleton._instances.pop(Config, None)

#     monkeypatch.setenv("INPUT_DIR", str(temp_input_dir_invalid))

#     src = LocalSource()
    
#     with pytest.raises(UnsupportedFileTypeError) as ext_error:
#         list(src.get_files())