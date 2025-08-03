from utils.config import Config
from source.base import BaseSource
from source.local import LocalSource
from source.imap import IMAPSource


def get_source_from_config() -> BaseSource:
    config = Config()
    
    if config.source_type == 'local':
        return LocalSource()
    
    elif config.source_type == 'imap':
        return IMAPSource()
    
    else:
        # TODO: Допилить исключение
        return ValueError(f"Неизвестный источник: {config.source_type}")