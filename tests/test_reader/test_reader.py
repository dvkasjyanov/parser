import os
import pytest
from unittest.mock import patch

from reader.reader import Reader
from tests.helpers import generate_docx_bytes, generate_pdf_bytes
from utils.custom_exceptions import UnsupportedFileTypeError


reader = Reader()

def test_read_file_docx():
    binary = generate_docx_bytes('Sample\nText')
    expected_text = 'Sample\nText'
    assert reader._read_file_docx(binary).strip() == expected_text.strip()

def test_read_file_pdf():
    binary = generate_pdf_bytes("She know\nI've got the SWAG")
    expected_text = "She know\nI've got the SWAG"
    assert reader._read_file_pdf(binary).strip() == expected_text.strip()


@pytest.mark.parametrize(
    "filename, text",
    [
        ("test_1.docx", "Foo\nBar"),
        ("test_2.pdf", "Fus\nRo\nDah")
    ]
)
def test_read_file_valid(filename: str, text: str):
    
    ext = os.path.splitext(filename)[1]
    
    if ext == ".docx":
        binary = generate_docx_bytes(text)
    elif ext == ".pdf":
        binary = generate_pdf_bytes(text)

    assert reader.read_file(filename, binary).strip() == text.strip()
    

def test_read_file_invalid():
    filename = 'abracadabra.txt'
    fake_bytes = b'irrelevant'

    with patch("reader.reader.logger.error") as mock_error:
        with pytest.raises(UnsupportedFileTypeError):
            reader.read_file(filename, fake_bytes)

    mock_error.assert_called_once()
    assert filename in mock_error.call_args[0][0]