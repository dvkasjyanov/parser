from abc import ABC, abstractmethod  # pragma: no cover
from io import BytesIO
import os
from typing import Iterable, Optional, Tuple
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
        self.supported_ext = (
            FileType.DOCX.value,
            FileType.PDF.value,
            FileType.ZIP.value,
        )

        self.file_ext = (FileType.DOCX.value, FileType.PDF.value)
        self.archive_ext = FileType.ZIP.value

    @abstractmethod
    def get_files_from_source(self) -> Iterable[Tuple[str, bytes]]:  # pragma: no cover
        """Возвращает итератор с кортежами (filename, file_bytes)
        для файлов .docx и .pdf и архивов .zip.

        Отвечает за работу с определённым источником
        (открытие директории, подключение к ресурсу).
        Позволяет работать с файлами как локально, так и удалённо.

        Конкретные реализации данного метода позволяют работать
        с множеством файлов, обрабатывая их по циклу, для
        каждого вида источника."""
        pass

    def get_docs_from_source(self) -> Iterable[Tuple[str, bytes]]:
        """Функция для фильтрации документов из итератора get_files_from_source."""
        for filename, file_bytes in self.get_files_from_source():
            _, ext = os.path.splitext(filename)
            if ext in self.file_ext:
                yield filename, file_bytes

    def get_archives_from_source(self) -> Iterable[Tuple[str, bytes]]:
        """Функция для фильтрации и обработки архивов из итератора get_files_from_source."""
        for filename, file_bytes in self.get_files_from_source():
            _, ext = os.path.splitext(filename)
            if ext in self.archive_ext:
                with ZipFile(BytesIO(file_bytes)) as archive:
                    for inner_name in archive.namelist():
                        _, ext = os.path.splitext(inner_name)
                        if self.ext_is_supported(ext):
                            result = (inner_name, archive.read(inner_name))
                            yield result

    def ext_is_supported(self, ext: str) -> bool:
        """Проверяет, данное расширение файла действительно поддерживается."""
        return ext in self.supported_ext

    def fetch_binary_safe(
        self, filename: str, content_fetcher
    ) -> Optional[Tuple[str, bytes]]:
        """
        Достаёт бинарник файла или логирует ошибку, если расширение не поддерживается.

        Args:
            filename (str): Имя файла.
            content_fetcher: Функция, возвращающая содержимое файла в двоичной форме.
        Returns:
            Tuple[str, bytes]: Кортеж из имени файла и его содержимого в двоичной форме.
        """
        ext = os.path.splitext(filename)[1]

        try:
            if self.ext_is_supported(ext):
                return filename, content_fetcher()
            else:
                raise UnsupportedFileTypeError(filename, ext)

        except UnsupportedFileTypeError:
            logger.error(f"Файл {filename} имеет неподдерживаемое расширение {ext}")

    def pypeline(self) -> Iterable[Tuple[str, bytes]]:
        """Направляет программу для работы с файлами и/или архивами в зависимости от режима."""
        match self.config.processing_mode:
            case "files":
                yield from self.get_docs_from_source()
            case "archives":
                yield from self.get_archives_from_source()
            case _:
                raise ValueError(
                    f"Неизвестный режим обработки: {self.config.processing_mode}"
                )
