from src.source.imap import IMAPSource
from unittest.mock import MagicMock, patch
from tests.helpers import MockConfig


def test_connect():
    config = MockConfig()
    imap = IMAPSource(config)

    with patch("src.source.imap.MailBox") as MockMailBox:
        mock_mailbox_instance = MagicMock()
        MockMailBox.return_value = mock_mailbox_instance

        result = imap.connect()

        MockMailBox.assert_called_once_with(config.mail_host)

        mock_mailbox_instance.login.assert_called_once_with(
            config.mail_username, config.mail_password
        )

        assert result == mock_mailbox_instance


import pytest
from types import SimpleNamespace


def test_imap_source_generic(monkeypatch):
    # Настройка конфигурации
    config = MockConfig()
    config.source_type = "imap"
    config.processing_mode = "files"

    source = IMAPSource(config)
    source.supported_ext = (".ok",)  # любое расширение для теста

    # Подготовка "сообщений" с вложениями
    messages = [
        SimpleNamespace(attachments=[SimpleNamespace(filename="file1.ok", payload=b"Data1")]),
        SimpleNamespace(attachments=[
            SimpleNamespace(filename="file2.ok", payload=b"Data2"),
            SimpleNamespace(filename="ignore.bad", payload=b"BadData")
        ])
    ]

    # Мокаем connect, чтобы возвращал объект с fetch, который отдаёт наши сообщения
    class DummyConnection:
        def __enter__(self):
            return self
        def __exit__(self, exc_type, exc_val, exc_tb):
            return False
        def fetch(self, *args, **kwargs):
            return messages

    monkeypatch.setattr(source, "connect", lambda: DummyConnection())

    results = list(source.get_files_from_source())

    filenames = [name for name, _ in results]
    contents = [content for _, content in results]

    assert "file1.ok" in filenames
    assert "file2.ok" in filenames
    assert "ignore.bad" not in filenames

    assert contents[filenames.index("file1.ok")] == b"Data1"
    assert contents[filenames.index("file2.ok")] == b"Data2"


def test_imap_source_exception(monkeypatch):
    config = MockConfig()
    config.source_type = "imap"
    config.processing_mode = "files"

    source = IMAPSource(config)
    source.supported_ext = (".ok",)

    # Мокаем connect, чтобы выбрасывалось исключение
    class DummyConnection:
        def __enter__(self):
            raise RuntimeError("Connection failed")
        def __exit__(self, exc_type, exc_val, exc_tb):
            return False

    monkeypatch.setattr(source, "connect", lambda: DummyConnection())

    # Метод get_files_from_source должен вернуть пустой генератор
    results = list(source.get_files_from_source())

    assert results == []