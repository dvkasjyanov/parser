import os
from docx import Document
from pypdf import PdfReader
from loguru import logger

from utils.custom_exceptions import UnsupportedFileTypeError    

class Reader:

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

        def wrapper(self, *args, **kwargs):
            result = method(self, *args, **kwargs)
            if isinstance(result, str):
                for key, value in pretty_dict.items():
                    result = result.replace(key, value)
            return result
        return wrapper
    
    @prettifier
    def read_file(self, filepath: str) -> str:
        """
        Читает текст из файлов .docx и .pdf.

        Args:
            filepath(str): Путь до файла.
        Returns:
            text(str): Текст, извлеченный из файла.
        """

        _, ext = os.path.splitext(filepath)

        # logger
        logger.info(f"Обработка файла: {filepath} | Расширение: {ext}")


        try:
            match ext:
                case ".docx":
                    return self.read_file_docx(filepath) 
                case ".pdf":
                    return self.read_file_pdf(filepath) 
                case _:
                    raise UnsupportedFileTypeError(filepath, ext)
            
        except Exception as e:
            logger.exception(f"Ошибка при обработке файла: {filepath}")
            raise  # Проброс ошибки


    def read_file_docx(self, filepath: str) -> str:
        text = []
        document = Document(filepath)
        for paragraph in document.paragraphs:
            if paragraph == '':
                continue
            text.append(paragraph.text)
        text = '\n'.join(text)
        return text

    def read_file_pdf(self, filepath: str) -> str:
        text = ''
        reader = PdfReader(filepath)
        for page in reader.pages:
            if page.extract_text():
                text += page.extract_text()
        return text
    
    
    
    