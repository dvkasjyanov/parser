import os
from typing import Iterable, Tuple

from source.base import BaseSource


class LocalSource(BaseSource):
    """Класс, отвечающий за работу с файлами, сохранёнными в локальной директории."""

    def get_files_from_source(self) -> Iterable[Tuple[str, bytes]]:

        for filename in os.listdir(self.config.input_dir):
            input_path = os.path.join(self.config.input_dir, filename)

            def _read():
                with open(input_path, "rb") as f:
                    return f.read()

            if self._ext_is_supported(input_path):
                yield from self.handler(filename, _read)
