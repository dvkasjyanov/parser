from unittest.mock import mock_open, patch
from src.source.local import LocalSource
from tests.helpers import MockConfig


def test_get_files_from_source():
    config = MockConfig()
    config.input_dir = "fake_dir"

    ls = LocalSource(config)

    fake_files = ["a.docx", "b.pdf"]
    fake_binary = b"fuz\nro\ndah"

    with patch("os.listdir", return_value=fake_files), patch(
        "builtins.open", mock_open(read_data=fake_binary)
    ) as mocked_open, patch.object(
        ls, "fetch_binary_safe", side_effect=lambda fn, cb: (fn, cb())
    ) as mock_fetch:

        results = list(ls.get_files_from_source())

    mocked_open.assert_any_call("fake_dir/a.docx", "rb")
    mocked_open.assert_any_call("fake_dir/b.pdf", "rb")

    assert mock_fetch.call_count == 2
    assert results == [("a.docx", fake_binary), ("b.pdf", fake_binary)]
