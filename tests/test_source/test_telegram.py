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


def test_get_files_from_source():
    config = MockConfig()
    client = TelegramSource(config)

    fake_binary = b"fuz\nro\ndah"

    fake_file1 = MagicMock()
    fake_file1.name = "a.docx"
    fake_file1.ext = ".docx"

    fake_file2 = MagicMock()
    fake_file2.name = "b.pdf"
    fake_file2.ext = ".pdf"

    fake_message1 = MagicMock()
    fake_message1.file = fake_file1

    fake_message2 = MagicMock()
    fake_message2.file = fake_file2

    mock_tg_client = MagicMock()
    mock_tg_client.get_messages.return_value = [fake_message1, fake_message2]

    def fake_download_media(message, bytes):
        return fake_binary

    mock_tg_client.download_media.side_effect = fake_download_media
    mock_tg_client.__enter__.return_value = mock_tg_client

    with patch.object(
        client, "connect_to_telegram", return_value=mock_tg_client
    ), patch.object(
        client, "fetch_binary_safe", side_effect=lambda fn, cb: (fn, cb())
    ) as mock_fetch:

        results = list(client.get_files_from_source())

        mock_tg_client.get_messages.assert_called_once_with(client.tg_target)

        assert mock_fetch.call_count == 2
        assert results == [("a.docx", fake_binary), ("b.pdf", fake_binary)]


def test_get_files_from_source_error():
    config = MockConfig()
    client = TelegramSource(config)

    with patch.object(
        client, "connect_to_telegram", side_effect=Exception
    ) as mock_tg_error, patch("loguru.logger.error") as mock_logger_error:

        list(client.get_files_from_source())

        mock_tg_error.assert_called_once()
        mock_logger_error.assert_called_once()
