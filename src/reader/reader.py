import os
from io import BytesIO
import warnings
from docx import Document
from loguru import logger

with warnings.catch_warnings():
    warnings.filterwarnings("ignore", category=DeprecationWarning)
    import fitz  # PyMuPDF

from utils.custom_exceptions import UnsupportedFileTypeError    

class Reader:
    """Класс, отвечающий за извлечение текста из файлов."""

    @staticmethod
    def prettifier(method):
        '''Метод не использует self и cls, но относится к классу.
        Закрепил за классом, вместо того, чтобы выносить отдельно.
        Использую исключительно как утилиту ридера.'''
        pretty_dict = {
            "*": "",
            "\xa0": " ",  # Неразрывный пробел
            "·": "",
            "•": ""
        }

        def wrapper(self, *args, **kwargs):  # pragma: no cover
            result = method(self, *args, **kwargs)
            if isinstance(result, str):
                for key, value in pretty_dict.items():
                    result = result.replace(key, value)
            return result
        return wrapper
    
    @prettifier
    def read_file(self, filename: str, file_bytes: bytes) -> str:
        """
        Читает текст из бинарных файлов .docx и .pdf.

        Args:
            filename (str): Имя файла.
            fily_bytes (bytes): Содержимое файла в двоичном формате.
        Returns:
            text(str): Текст, извлеченный из файла.
        """

        _, ext = os.path.splitext(filename)

        # logger
        logger.info(f"Обработка файла: {filename} | Расширение: {ext}")

        try:
            match ext:
                case ".docx":
                    return self._read_file_docx(file_bytes) 
                case ".pdf":
                    return self._read_file_pdf(file_bytes) 
                case _:
                    raise UnsupportedFileTypeError(filename, ext)
            
        except Exception as e:
            logger.error(f"Ошибка при обработке файла: {filename}")
            raise  # Проброс ошибки


    def _read_file_docx(self, file_bytes: bytes) -> str:
        doc = Document(BytesIO(file_bytes))
        return '\n'.join(p.text for p in doc.paragraphs)

    def _read_file_pdf(self, file_bytes: bytes) -> str:
        with fitz.open(stream=file_bytes, filetype='pdf') as doc:
            return '\n'.join(page.get_text() for page in doc)