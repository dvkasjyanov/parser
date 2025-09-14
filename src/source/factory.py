from utils.config import Config
from source.base import BaseSource
from source.local import LocalSource
from source.imap import IMAPSource
from source.telegram import TelegramSource


def get_source_from_config(config: Config) -> BaseSource:
    """Выбирает конкретный источник в зависимости от
    параметра config.source_type."""

    if config.source_type == "local":
        return LocalSource(config)

    elif config.source_type == "imap":
        return IMAPSource(config)

    elif config.source_type == "telegram":
        return TelegramSource(config)

    else:
        raise ValueError(f"Неизвестный источник: {config.source_type}")



# TODO:
# slovar = {}

# slovar.get(config.source_type)

# TODO: Работа с несколькими источниками асинхронно
