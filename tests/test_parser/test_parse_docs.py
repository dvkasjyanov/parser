import os
import pytest
from unittest.mock import MagicMock, patch, ANY
from parser.parser import Parser
from tests.helpers import MockConfig
from typing import List, NamedTuple, Tuple


TestCase = NamedTuple(
    "TestCase",
    [
        ("input_files", List[Tuple[str, bytes]]),
        ("expected_processed", int),
        ("expected_failed", int),
    ],
)


# Параметры: (входные файлы, сколько успешно, сколько неуспешно)
test_cases = [
    TestCase(
        input_files=[("file1.docx", b"valid data"), ("file2.pdf", b"valid data 2")],
        expected_processed=2,
        expected_failed=0,
    ),
    TestCase(
        input_files=[("good.docx", b"valid data"), ("bad.pdf", b"bad data")],
        expected_processed=1,
        expected_failed=1,
    ),
    TestCase(
        input_files=[],
        expected_processed=0,
        expected_failed=0,
    ),
]


@pytest.mark.parametrize("input_files, expected_processed, expected_failed", test_cases)
def test_parse_docs_param(input_files, expected_processed, expected_failed):
    config = MockConfig()

    with patch("parser.parser.get_source_from_config") as mock_get_source, patch(
        "parser.parser.Reader"
    ) as MockReader, patch("parser.parser.Extractor") as MockExtractor, patch(
        "parser.parser.Parser.save_to_json", return_value=None
    ) as mock_save_to_json:

        mock_source = MagicMock()
        mock_get_source.return_value = mock_source
        mock_source.pypeline.return_value = input_files

        reader_inst = MagicMock()
        MockReader.return_value = reader_inst

        # Чтобы эмулировать ошибку при чтении "плохого" файла,
        # делаем side_effect: для bad файла - Exception, иначе - "fake text"
        def reader_side_effect(filename, file_bytes):
            if b"bad" in file_bytes:
                raise ValueError("Invalid data")
            return "fake text"

        reader_inst.read_file.side_effect = reader_side_effect

        extractor_inst = MagicMock()
        MockExtractor.return_value = extractor_inst
        extractor_inst.extract_all.return_value = {"fake": "json"}

        parser = Parser(config)
        parser.parse_docs()

        assert mock_save_to_json.call_count == expected_processed

        assert reader_inst.read_file.call_count == len(input_files)

        for filename, content in input_files:
            reader_inst.read_file.assert_any_call(filename, content)

        assert extractor_inst.extract_all.call_count == expected_processed

        assert parser.processed_files == expected_processed
        assert parser.failed_files == expected_failed
        assert parser.total_files == len(input_files)
