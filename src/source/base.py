from abc import ABC, abstractmethod  # pragma: no cover
from io import BytesIO
import os
from typing import Iterable, Tuple
from zipfile import ZipFile
from loguru import logger

from enums.file_types import FileType
from utils.config import Config
from utils.custom_exceptions import UnsupportedFileTypeError  # pragma: no cover


class BaseSource(ABC):
    """Базовый абстрактный класс для работы с различными источниками
    (локальная директория, почта, Telegram etc.).

    Осуществляет фильтрацию файлов - передаёт в Parser только
    файлы с поддерживаемыми расширениями.
    """

    def __init__(self, config: Config):  # pragma: no cover
        self.config = config
        self.file_ext = (FileType.DOCX.value, FileType.PDF.value)
        self.archive_ext = (FileType.ZIP.value,)

        # Работаем либо с документами, либо с архивами.
        match self.config.processing_mode:
            case "files":
                self.supported_ext = self.file_ext
                self.handler = self._doc_handler
            case "archives":
                self.supported_ext = self.archive_ext
                self.handler = self._archive_handler
            case _:
                raise ValueError(
                    f"Неизвестный режим обработки: {self.config.processing_mode}"
                )

    @abstractmethod
    def get_files_from_source(self) -> Iterable[Tuple[str, bytes]]:  # pragma: no cover
        """Возвращает генератор с кортежами (filename, file_bytes)
        для файлов .docx и .pdf. Может работать с документами из
        архивов .zip.

        Отвечает за работу с определённым источником
        (открытие директории, подключение к ресурсу).
        Позволяет работать с файлами как локально, так и удалённо.

        Конкретные реализации данной функции позволяют работать
        с множеством файлов через генератор. Подходит для
        каждого вида поддерживаемых источников."""
        pass

    def _ext_is_supported(self, filename: str) -> bool:
        """Проверка файла на поддерживаемое расширение.
        Логирует имена файлов с неподдерживаемым расширением."""

        _, ext = os.path.splitext(filename)
        try:
            if ext in self.supported_ext:
                return True
            else:
                raise UnsupportedFileTypeError(filename, ext)

        except UnsupportedFileTypeError:
            logger.error(f"Файл {filename} имеет неподдерживаемое расширение {ext}")
            return False

    def _doc_handler(
        self, filename: str, content_fetcher
    ) -> Iterable[Tuple[str, bytes]]:
        """Функция для обработки документов.
        Возвращает название файла и его содержимое в бинарном формате.

        Args:
            filename (str): Имя файла.
            content_fetcher: Функция, возвращающая содержимое файла в двоичной форме.
        Returns:
            Содержимое файла в двоичной форме."""

        file_bytes = self._fetch_binary(content_fetcher)
        result = (filename, file_bytes)
        if result:
            yield result

    def _archive_handler(
        self, filename: str, content_fetcher
    ) -> Iterable[Tuple[str, bytes]]:
        """Функция для обработки архивов.
        Возвращает итератор с названиями файлов и их содержимым в бинарном формате.

        Args:
            filename (str): Имя файла.
            content_fetcher: Функция, возвращающая содержимое файла в двоичной форме.
        Returns:
            Содержимое файла в двоичной форме."""

        file_bytes = self._fetch_binary(content_fetcher)
        with ZipFile(BytesIO(file_bytes)) as archive:
            logger.info(f"Обработка архива {filename}")
            for inner_name in archive.namelist():
                _, ext = os.path.splitext(inner_name)
                if ext in self.file_ext:
                    result = (inner_name, archive.read(inner_name))
                    if result:
                        yield result

    @staticmethod
    def _fetch_binary(content_fetcher) -> bytes:
        """
        Достаёт бинарник файла.

        Args:
            content_fetcher: Функция, возвращающая содержимое файла в двоичной форме.
        Returns:
            Содержимое файла в двоичной форме.
        """
        return content_fetcher()
