import pytest
from source.local import LocalSource
from tests.helpers import MockConfig

def create_file(path, content: bytes):
    with open(path, "wb") as f:
        f.write(content)

def test_local_source_generic(tmp_path):
    config = MockConfig()
    config.source_type = "local"
    config.processing_mode = "files"
    config.input_dir = tmp_path

    source = LocalSource(config)

    # Переопределяем supported_ext для теста (любой набор расширений)
    source.supported_ext = (".ok",)

    create_file(tmp_path / "file1.ok", b"Content1")      # поддерживаемый
    create_file(tmp_path / "file2.ok", b"Content2")      # поддерживаемый
    create_file(tmp_path / "ignore.bad", b"Ignore me")   # неподдерживаемый

    # Получаем файлы через get_files_from_source
    results = list(source.get_files_from_source())

    filenames = [name for name, _ in results]
    contents = [content for _, content in results]

    assert "file1.ok" in filenames
    assert "file2.ok" in filenames
    assert "ignore.bad" not in filenames

    assert contents[filenames.index("file1.ok")] == b"Content1"
    assert contents[filenames.index("file2.ok")] == b"Content2"