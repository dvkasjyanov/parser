import os
from typing import Iterable, Tuple
from source.base import BaseSource

from utils.config import Config

class LocalSource(BaseSource):
    def __init__(self) -> None:
        config = Config()
        self.input_dir = config.input_dir

    def get_files(self) -> Iterable[Tuple[str, bytes]]:
        for filename in os.listdir(self.input_dir):
            if filename.endswith(('.docx', '.pdf')):
                input_path = os.path.join(self.input_dir, filename)
                with open(input_path, 'rb') as f:
                    yield filename, f.read()  # get_files - генератор

# TODO: Допилить исключения

