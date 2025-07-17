import os
import sys
from typing import Optional
import loguru


def create_logger(
    level: Optional[str] = None, format: Optional[str] = None
) -> "loguru.Logger":
    """Создать новый логгер.

    Args:
        level (Optional[str], optional): Уровень логирования. Defaults to None.
        format (Optional[str], optional): Формат сообщения. Defaults to None.

    Returns:
        loguru.Logger: Новый логгер.
    """

    # TODO: Доработать самостоятельно. Добавить параметры и их настройки.

    # Пример параметров из переменных окружения
    level = level if level else os.environ.get("LOG_LEVEL", "INFO")
    format = format if format else os.environ.get("LOG_FORMAT", "{message}")

    loguru.logger.remove()
    loguru.logger.add(sys.stdout, level=level, format=format)

    if file := os.environ.get("LOG_FILE", None):
        loguru.logger.add(file, level=level, format=format)

    return loguru.logger
