"""Логирование:
Логировать тип и путь обрабатываемого файла, а также все ошибки."""

# from typing import Optional
import loguru


def create_logger(logfile_name: str) -> "loguru.Logger":
    """Создать новый логгер.

    Args:
        level (Optional[str], optional): Уровень логирования. Defaults to None.
        format (Optional[str], optional): Формат сообщения. Defaults to None.

    Returns:
        loguru.Logger: Новый логгер.
    """

    loguru.logger.add(logfile_name, format='{time} {level} {message}')

    return loguru.logger