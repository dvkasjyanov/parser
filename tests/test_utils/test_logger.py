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


# @pytest.mark.parametrize(
#     "log_file_env, log_level_env, log_format_env",
#     [
#         ("1st_test.log", "DEBUG", "MY_FORMAT"),
#         ("2nd_test.log", "MY_LEVEL", "EZ_FORMAT")
#     ],
# )
# def test_logger_params_env(monkeypatch, log_file_env: str, log_level_env: str, log_format_env: str):
#     '''Загружаем параметры указанные в .env.'''
#     from src.utils.logger import create_logger

#     monkeypatch.setenv("LOG_FILE", log_file_env)
#     monkeypatch.setenv("LOG_LEVEL", log_level_env)
#     monkeypatch.setenv("LOG_FORMAT", log_format_env)

#     with patch("loguru.logger.add") as mock_add, patch("loguru.logger.remove"):

#         create_logger()
#         _, kwargs = mock_add.call_args

#         assert isinstance(kwargs["sink"], str)
#         assert kwargs["sink"] == log_file_env
#         assert kwargs["level"] == log_level_env
#         assert kwargs["format"] == log_format_env
#         assert kwargs["mode"] == "w"


# def test_logger_params_default(monkeypatch):
#     '''Загружаем дефолтные параметры при их отсутствии в .env.'''
#     from src.utils.logger import create_logger

#     monkeypatch.delenv("LOG_FILE", raising=False)
#     monkeypatch.delenv("LOG_LEVEL", raising=False)
#     monkeypatch.delenv("LOG_FORMAT", raising=False)

#     with patch("loguru.logger.add") as mock_add, patch("loguru.logger.remove"):

#         create_logger()
#         _, kwargs = mock_add.call_args

#         assert isinstance(kwargs["sink"], str)
#         assert kwargs["sink"] == "logs/doc_parser.log"
#         assert kwargs["level"] == "INFO"
#         assert kwargs["format"] == "{time:DD-MM-YYYY HH:mm:ss} | {level} | {message}"
#         assert kwargs["mode"] == "w"
