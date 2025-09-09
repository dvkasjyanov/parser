from source.telegram import TelegramSource
from unittest.mock import MagicMock, patch
from tests.helpers import MockConfig


def test_connect_to_telegram():
    config = MockConfig()

    with patch("source.telegram.TelegramClient") as MockTgClient:
        mock_tg_client_instance = MagicMock()
        MockTgClient.return_value = mock_tg_client_instance

        source = TelegramSource(config)
        client = source.connect_to_telegram()

        MockTgClient.assert_called_once_with(
            session=config.tg_session_name,
            api_id=config.tg_api_id,
            api_hash=config.tg_api_hash,
        )

        assert client == mock_tg_client_instance


import pytest
from types import SimpleNamespace


def test_telegram_source_generic(monkeypatch):
    # Конфиг для теста
    config = MockConfig()
    config.source_type = "telegram"
    config.processing_mode = "files"

    source = TelegramSource(config)
    source.supported_ext = (".ok",)  # любое расширение для теста

    # Подготовка сообщений с "файлами"
    messages = [
        SimpleNamespace(file=SimpleNamespace(name="file1.ok")),
        SimpleNamespace(file=SimpleNamespace(name="file2.ok")),
        SimpleNamespace(file=SimpleNamespace(name="ignore.bad"))
    ]

    # Мокаем метод connect_to_telegram
    class DummyClient:
        def __enter__(self):
            return self
        def __exit__(self, exc_type, exc_val, exc_tb):
            return False
        def get_messages(self, target):
            return messages
        def download_media(self, message, _type):
            # Возвращаем байты с именем файла для простоты
            return f"data_for_{message.file.name}".encode()

    monkeypatch.setattr(source, "connect_to_telegram", lambda: DummyClient())

    results = list(source.get_files_from_source())

    filenames = [name for name, _ in results]
    contents = [content for _, content in results]

    # Прошли только поддерживаемые файлы
    assert "file1.ok" in filenames
    assert "file2.ok" in filenames
    assert "ignore.bad" not in filenames

    # Проверка содержимого
    assert contents[filenames.index("file1.ok")] == b"data_for_file1.ok"
    assert contents[filenames.index("file2.ok")] == b"data_for_file2.ok"


def test_telegram_source_exception(monkeypatch):
    config = MockConfig()
    config.source_type = "telegram"
    config.processing_mode = "files"

    source = TelegramSource(config)
    source.supported_ext = (".ok",)

    # Мокаем connect_to_telegram, чтобы он вызывал исключение
    class DummyClient:
        def __enter__(self):
            raise RuntimeError("Connection failed")
        def __exit__(self, exc_type, exc_val, exc_tb):
            return False

    monkeypatch.setattr(source, "connect_to_telegram", lambda: DummyClient())

    # Метод get_files_from_source должен вернуть пустой генератор
    results = list(source.get_files_from_source())

    # Проверяем, что генератор ничего не вернул
    assert results == []