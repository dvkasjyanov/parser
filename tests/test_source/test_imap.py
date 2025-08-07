from unittest.mock import MagicMock, patch
from src.source.imap import IMAPSource
from tests.helpers import MockConfig


def test_connect():
    config = MockConfig()

    imap = IMAPSource(config)

    with patch('src.source.imap.MailBox') as MockMailBox:
        mock_mailbox_instance = MagicMock()
        MockMailBox.return_value = mock_mailbox_instance

        result = imap.connect()

        MockMailBox.assert_called_once_with(config.mail_host)

        mock_mailbox_instance.login.assert_called_once_with(
            config.mail_username,
            config.mail_password,
            'Inbox'
        )

        assert result == mock_mailbox_instance


def test_get_files_from_source():
    config = MockConfig()
    imap = IMAPSource(config)

    fake_binary = b'fuz\nro\ndah'

    fake_attachment = MagicMock()
    fake_attachment.filename = 'a.docx'
    fake_attachment.payload = fake_binary

    fake_attachment2 = MagicMock()
    fake_attachment2.filename = 'b.pdf'
    fake_attachment2.payload = fake_binary

    fake_message = MagicMock()
    fake_message.attachments = [fake_attachment, fake_attachment2]

    mock_mailbox = MagicMock()
    mock_mailbox.__enter__.return_value = mock_mailbox  # Для контекстного менеджера
    mock_mailbox.fetch.return_value = [fake_message]


    with patch('src.source.imap.IMAPSource.connect', return_value=mock_mailbox) as mock_connect, \
         patch.object(imap, 'fetch_binary_safe', side_effect=lambda fn, cb: (fn, cb())) as mock_fetch:
        
        results = list(imap.get_files_from_source())

        mock_connect.assert_called_once()
        mock_mailbox.fetch.assert_called_once()

        assert fake_attachment.payload is not None
        assert fake_attachment2.payload is not None

        assert mock_fetch.call_count == 2
        assert results == [('a.docx', fake_binary), ('b.pdf', fake_binary)]


def test_get_files_from_source_error():
    config = MockConfig()
    imap = IMAPSource(config)

    with patch.object(imap, 'connect', side_effect=Exception) as mock_imap_error, \
         patch('loguru.logger.error') as mock_logger_error:
        
        list(imap.get_files_from_source())

        mock_imap_error.assert_called_once()
        mock_logger_error.assert_called_once()