from io import StringIO
from unittest.mock import patch
from loguru import logger
import pytest
from utils.logger import create_logger


def test_create_loggers(monkeypatch):
    monkeypatch.setenv("LOG_LEVEL", "WARNING")
    monkeypatch.delenv("LOG_FORMAT")

    logger = create_logger()
    logger.error("hi err")

    assert len(logger._core.handlers) == 1

    monkeypatch.setenv("LOG_FILE", "/tmp/ttttest.log")
    logger2 = create_logger(level="INFO")
    logger.info("hi info")

    assert len(logger2._core.handlers) == 2
    assert len(logger._core.handlers) == 2


def test_log_before_disable(writer):

    logger.add(writer, format="{message}")
    logger.enable("")
    logger.debug("yes")

    logger.disable("")
    logger.debug("nope")
    logger.enable("")  # !!!

    result = writer.read()
    assert result == "yes\n"


@patch("sys.stdout", new_callable=StringIO)
@pytest.mark.parametrize(
    "need_mp, level, format, expected",
    (
        (False, "DEBUG", "-{message}-", "-hi-\n"),
        (False, "INFO", "{message}", ""),
        (True, "DEBUG", "{message}", ""),
    ),
)
def test_create_logger(mock_stdout, monkeypatch, need_mp, level, format, expected):
    if need_mp:
        monkeypatch.setenv("LOG_LEVEL", "WARNING")
        monkeypatch.delenv("LOG_FORMAT", raising=False)
        monkeypatch.delenv("LOG_FILE", raising=False)
        logger = create_logger()
    else:
        logger = create_logger(level=level, format=format)
    logger.debug("hi")

    res = mock_stdout.getvalue()
    assert res == expected
