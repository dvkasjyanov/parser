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

    Returns:
        loguru.Logger: Новый логгер.
    """

    # === Достаём параметры ===
    logfile_name = logfile_name
    level = level
    format = format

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