from abc import ABC, abstractmethod  # pragma: no cover
import os
from typing import Iterable, Optional, Tuple

from loguru import logger

from enums.file_types import FileType
from utils.custom_exceptions import UnsupportedFileTypeError  # pragma: no cover


class BaseSource(ABC):
    '''Базовый класс для работы с различными источниками (локальная директория, почта, Telegram etc.)'''
    
    SUPPORTED_EXT = (FileType.DOCX.value, FileType.PDF.value)

    @abstractmethod
    def get_files_from_source(self) -> Iterable[Tuple[str, bytes]]: 
        """Возвращает итератор с кортежами (filename, file_bytes).

        Отвечает за работу с определённым источником (открытие директории, подключение к ресурсу). 
        Позволяет работать с файлами как локально, так и удалённо."""
        pass


    def ext_is_supported(self, ext: str) -> bool:
        '''Проверяет, что файл с данным расширением действительно поддерживается.'''
        return ext in self.SUPPORTED_EXT
    
    def read_file_safe(self, filename: str, content_fetcher) -> Optional[Tuple[str, bytes]]:
        """
        Читает файл или логирует ошибку, если расширение не поддерживается.
        
        Args:
            filename (str): Имя файла.
            content_fetcher: Функция, возвращающая содержимое файла в двоичной форме.
        Returns:
            Tuple[str, bytes]: Кортеж из имени файла и его содержимого в двоичной форме.
        """
        _, ext = os.path.splitext(filename)

        try:
            if self.ext_is_supported(ext):
                return filename, content_fetcher()
            else:
                raise UnsupportedFileTypeError(filename, ext)
            
        except UnsupportedFileTypeError:
            logger.error(f"Ошибка при обработке файла: {filename}")
            return None