import pytest
from tests.helpers import MockConfig
from source.local import LocalSource
from utils.custom_exceptions import UnsupportedFileTypeError

# TODO: ДОПИЛИТЬ!
def test_get_files_from_source_valid(monkeypatch, temp_input_dir_valid):

    monkeypatch.setenv("tests.helpers.MockConfig.input_dir", str(temp_input_dir_valid))
    config = MockConfig()

    src = LocalSource(config)
    files = list(src.get_files_from_source())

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