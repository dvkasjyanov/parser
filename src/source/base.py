from abc import ABC, abstractmethod
from typing import Iterable, Tuple


class BaseSource(ABC):
    @abstractmethod
    def get_files(self) -> Iterable[Tuple[str, bytes]]:
        '''Возвращает итератор (filename, file_bytes).
        Позволяет работать с файлами как локально, так и удалённо.'''
        pass
    