from utils.config import Config
from source.base import BaseSource
from source.local import LocalSource
from source.imap import IMAPSource


def get_source_from_config(config: Config) -> BaseSource:
    """Выбирает конкретный источник в зависимости от параметра config.source_type."""
    
    # В будущем подключу возможность работать асинхронно с несколькими видами источников.

    if config.source_type == 'local':
        return LocalSource(config)
    
    elif config.source_type == 'imap':
        return IMAPSource(config)
    

    
# TODO: Допилить исключение
# else:
#     return ValueError(f"Неизвестный источник: {config.source_type}")


# TODO: Работа с несколькими источниками