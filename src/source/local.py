import os
from typing import Iterable, Tuple

from loguru import logger
from source.base import BaseSource

from utils.config import Config

class LocalSource(BaseSource):
    """Класс, отвечающий за работу с файлами, сохранёнными в локальной директории."""

    def get_files_from_source(self) -> Iterable[Tuple[str, bytes]]:
        
        for filename in os.listdir(self.config.input_dir):
            input_path = os.path.join(self.config.input_dir, filename)

            def _read():
                with open(input_path, 'rb') as f:
                    return f.read()  
                
            result = self.fetch_binary_safe(filename, _read)
            if result is not None:
                yield result  # get_files_from_source - генератор 