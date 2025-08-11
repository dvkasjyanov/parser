from unittest.mock import patch, AsyncMock
from src.source.telegram import TelegramSource
from tests.helpers import MockConfig


@patch("src.source.telegram.TelegramClient")
def test_get_files(mock_client_class):
    config = MockConfig()
    mock_client = mock_client_class.return_value
    mock_client.start = AsyncMock()
    mock_client.disconnect = AsyncMock()

    async def mock_iter_messages(*args, **kwargs):
        for name, content in [("file1.pdf", b"c1"), ("file2.docx", b"c2")]:
            m = AsyncMock()
            m.media.document.attributes = [type("Attr", (), {"file_name": name})()]
            m.download_media = AsyncMock(side_effect=lambda f, c=content: f.write(c))
            yield m

    mock_client.iter_messages = lambda *a, **kw: mock_iter_messages()

    source = TelegramSource(config)
    files = list(source.get_files_from_source())

    assert files == [("file1.pdf", b"c1"), ("file2.docx", b"c2")]
