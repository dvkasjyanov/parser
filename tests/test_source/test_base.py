from unittest.mock import patch
import pytest
from src.source.base import BaseSource
from tests.helpers import MockConfig, create_dummy_files
from utils.custom_exceptions import UnsupportedFileTypeError



class DummySource(BaseSource):
    '''Тестовый класс для проверки методов класса BaseSource.
    
    Т.к. класс BaseSource является абстрактным, то нет возможности создавать его экземпляры напрямую.
    DummySource решает эту проблему.'''

    def __init__(self, config, files):
        super().__init__(config)
        self._files = files

    def get_files_from_source(self):
        yield from self._files



def test_get_docs_from_source():
    config = MockConfig()
    dummy_files = create_dummy_files()
    source = DummySource(config, dummy_files)

    assert list(source.get_docs_from_source()) == [('file1.docx', b'Foo\nBar'), ('file2.pdf', b'Fuz\nRo\nDah')]

def test_get_archives_from_source():
    config = MockConfig()
    dummy_files = create_dummy_files()
    source = DummySource(config, dummy_files)

    assert list(source.get_archives_from_source()) == [('file1.docx', b'Foo\nBar'), ('file2.pdf', b'Fuz\nRo\nDah')]



@pytest.mark.parametrize(
    'extention, result',
    [
        ('.docx', True),
        ('.pdf', True),
        ('.zip', True),
        ('', False),
        ('.txt', False)
    ]
)
def test_ext_is_supported(extention: str, result: bool):
    config = MockConfig()
    dummy_files = create_dummy_files()
    source = DummySource(config, dummy_files)

    assert source.ext_is_supported(extention) == result



@pytest.mark.parametrize(
    'filename, binary',
    [
        ('file.docx', b'Binary\nFile'),
        ('elif.pdf', b'eliF\nyraniB'),
    ]
)
def test_fetch_binary_safe(filename: str, binary: bytes):
    config = MockConfig()
    source = DummySource(config, [])

    result = source.fetch_binary_safe(filename, lambda: binary)
    assert result == (filename, binary)

def test_fetch_binary_not_so_safe_after_all():
    config = MockConfig()
    source = DummySource(config, [])

    assert source.fetch_binary_safe('bad.txt', lambda: b'dsnt_mttr') == None




@pytest.mark.parametrize('processing_mode', ['files', 'archives'])
def test_pypeline(processing_mode: str):
    config = MockConfig()
    config.processing_mode = processing_mode
    source = DummySource(config, [])

    with patch.object(BaseSource, 'get_docs_from_source', return_value=[]) as mock_files, \
         patch.object(BaseSource, 'get_archives_from_source', return_value=[]) as mock_archive:
        
        list(source.pypeline())

        if config.processing_mode == 'files':
            mock_files.assert_called()
            mock_archive.assert_not_called()
        elif config.processing_mode == 'archives':
            mock_files.assert_not_called()
            mock_archive.assert_called()


def test_pypeline_invalid():
    config = MockConfig()
    config.processing_mode = 'invalid'
    source = DummySource(config, [])

    with pytest.raises(ValueError):
        list(source.pypeline())