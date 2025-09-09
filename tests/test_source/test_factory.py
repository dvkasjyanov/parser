import pytest
from source.base import BaseSource
from source.local import LocalSource
from source.imap import IMAPSource
from source.telegram import TelegramSource
from source.factory import get_source_from_config

from tests.helpers import MockConfig


@pytest.mark.parametrize(
    "source_type, source_class",
    [
        ("local", LocalSource),
        ("imap", IMAPSource),
        ("telegram", TelegramSource),
    ],
)
def test_get_source_from_config_valid(source_type: str, source_class: BaseSource):
    config = MockConfig()
    config.source_type = source_type
    assert isinstance(get_source_from_config(config), source_class)


def test_get_source_from_config_invalid():
    config = MockConfig()
    config.source_type = "unsupported"
    with pytest.raises(ValueError):
        get_source_from_config(config)
