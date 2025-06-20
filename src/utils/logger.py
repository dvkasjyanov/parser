import os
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
    # os.environ.get("LOG_LEVEL", "INFO")
    # os.environ.get("LOG_FORMAT", ...............)
    return loguru.logger
