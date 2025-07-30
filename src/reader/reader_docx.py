from reader_abc import Reader
from docx import Document


class ReaderDOCX(Reader):

    def read(self, filepath: str) -> str:
        text = []
        document = Document(filepath)
        for paragraph in document.paragraphs:
            if paragraph == '':
                continue
            text.append(paragraph.text)
        return text
