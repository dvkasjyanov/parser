from reader_abc import Reader
from PyPDF2 import PdfReader


class ReaderPDF(Reader):

    def read(self, filepath: str) -> str:
        text = ''
        reader = PdfReader(filepath)
        for page in reader.pages:
            if page.extract_text():
                text += page.extract_text()
        return text
