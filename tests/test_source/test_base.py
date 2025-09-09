from unittest.mock import patch
import pytest
from tests.helpers import DummySource, MockConfig, create_zip_binary


@pytest.mark.parametrize(
    "processing_mode, expected_ext, expected_handler, expect_exception",
    [
        ("files", (".docx", ".pdf"), "_doc_handler", False),
        ("archives", (".zip",), "_archive_handler", False),
        ("invalid_mode", None, None, True),  # неподдерживаемый режим
    ]
)
def test_base_source_init(processing_mode, expected_ext, expected_handler, expect_exception):
    config = MockConfig()
    config.processing_mode = processing_mode

    if expect_exception:
        with pytest.raises(ValueError) as exc_info:
            DummySource(config, [])
        assert "Неизвестный режим обработки" in str(exc_info.value)
    else:
        source = DummySource(config, [])
        assert source.supported_ext == expected_ext
        handler_attr = getattr(source, expected_handler)
        assert source.handler == handler_attr

def test_ext_is_supported_files():
    config = MockConfig()
    source = DummySource(config, [])

    assert source._ext_is_supported("test.docx")
    assert source._ext_is_supported("test.pdf")

    assert not source._ext_is_supported("fail.txt")
    
def test_ext_is_supported_archives():
    config = MockConfig()
    config.processing_mode = 'archives'
    source = DummySource(config, [])

    assert source._ext_is_supported("test.zip")
    assert not source._ext_is_supported("fail.rar")

def test_doc_handler():
    config = MockConfig()
    source = DummySource(config, [])

    def fake_fetcher():
        return b"Hello, World!"
    
    # Используем _doc_handler напрямую
    # Так как он является генератором, то он "лениво" итерирует. 
    # Привожу его к списку.
    results = list(source._doc_handler("file.docx", fake_fetcher))

    # Проверяем, что вернулся правильный кортеж (filename, bytes)
    assert len(results) == 1
    filename, content = results[0]
    assert filename == "file.docx"
    assert content == b"Hello, World!"

def test_archive_handler():
    config = MockConfig()
    config.processing_mode = 'archives'
    source = DummySource(config, [])

    # Создаём тестовый zip с разными файлами
    zip_bytes = create_zip_binary({
        "file1.docx": b"ABC",
        "file2.pdf": b"DEF",
        "ignore.txt": b"NO" 
    })

    def fake_fetcher():
        return zip_bytes

    # Используем _archive_handler напрямую
    results = list(source._archive_handler("archive.zip", fake_fetcher))

    # Проверяем, что обработались только .docx и .pdf
    names = [name for name, _ in results]
    contents = [content for _, content in results]

    assert "file1.docx" in names
    assert "file2.pdf" in names
    assert "ignore.txt" not in names

    assert contents[names.index("file1.docx")] == b"ABC"
    assert contents[names.index("file2.pdf")] == b"DEF"