import os
import sys
from typing import Optional
import loguru


def configure_logger(log_path: str, log_level: str, log_format: str) -> None:
    """Создаем логер который выводит данные в файл и в консоль

    Args:
        log_path (_type_): Путь для файла с логами
        log_level (str): Уровень логгирования
        log_format (str): Формат логов
    """

    # TODO: Доработать самостоятельно. Добавить параметры и их настройки.

    # Пример параметров из переменных окружения
    level = log_level if log_level else os.environ.get("LOG_LEVEL", "INFO")
    format = log_format if log_format else os.environ.get("LOG_FORMAT", "{message}")

    loguru.logger.remove()
    loguru.logger.add(sys.stdout, level=level, format=format)

    if file := log_path:
        loguru.logger.add(file, level=level, format=format)

    return loguru.logger