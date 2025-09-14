from unittest.mock import (
    patch,
)  # Позволяет проверить, с какими именно параметрами была вызвана функция. У loguru закрытый API
import pytest


@pytest.mark.parametrize(
    "name, lvl, fmt",
    [
        ("1st_test.log", "TRACE", "MY_FORMAT"),
        ("2nd_test.log", "DEBUG", "{time:DD-MM-YYYY HH:mm:ss} - {level} - {message}"),
    ],
)
def test_logger_params_given(name: str, lvl: str, fmt: str):
    """Параметры передаются в функции."""
    from src.utils.logger import create_logger

    with patch("loguru.logger.add") as mock_add, patch(
        "loguru.logger.remove"
    ) as mock_remove:

        create_logger(logfile_name=name, level=lvl, format=fmt)

        mock_remove.assert_called_once()
        _, kwargs = mock_add.call_args

        assert isinstance(kwargs["sink"], str)
        assert kwargs["sink"] == name
        assert kwargs["level"] == lvl
        assert kwargs["format"] == fmt
        assert kwargs["mode"] == "w"
