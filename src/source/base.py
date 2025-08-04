from abc import ABC, abstractmethod  # pragma: no cover
from typing import Iterable, Tuple  # pragma: no cover


class BaseSource(ABC):  # pragma: no cover
    @abstractmethod
    def get_files(self) -> Iterable[Tuple[str, bytes]]:
        '''Возвращает итератор (filename, file_bytes).
        Позволяет работать с файлами как локально, так и удалённо.'''
        pass