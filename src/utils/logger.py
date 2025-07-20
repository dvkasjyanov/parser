"""Логирование:
Логировать тип и путь обрабатываемого файла, а также все ошибки."""

import os
from typing import Optional
import loguru


def create_logger(
        logfile_name: Optional[str] = None, 
        level: Optional[str] = None, 
        format: Optional[str] = None,
    ) -> "loguru.Logger":
    """Создать новый логгер.

    Args:
        logfile_name: (str, optional): Имя файла для логов. 
        level (Optional[str], optional): Уровень логирования. 
        format (Optional[str], optional): Формат сообщения. 

        Defaults to None.
        Если значения аргумента None, то берём для него значение из .env. 

    Returns:
        loguru.Logger: Новый логгер.
    """

    # === Достаём дефолты из .env ===
    logfile_name = logfile_name if logfile_name else os.getenv("LOG_FILE", "logs/doc_parser.log")  # Второй параметр getenv - по умолчанию.
    level = level if level else os.getenv("LOG_LEVEL", "INFO")
    format = format if format else os.getenv("LOG_FORMAT", "{time:YYYY-MM-DD HH:mm:ss} | {level} | {message}")

    # === Очистка всех handler/sink ===
    loguru.logger.remove()  


    # # === Логирование в консоль (sink дефолтный) ===
    # loguru.logger.add( 
    #     level=level, 
    #     format=format,
    # )

    # === Логирование в файл ===
    loguru.logger.add( 
        sink=logfile_name,
        level=level, 
        format=format,
        mode='w'  # Перезапись
    )

    return loguru.logger