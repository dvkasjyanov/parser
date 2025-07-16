from loguru import logger

# add создаёт handler/sink - обработчик, который показывает, куда отправить лог-сообщение.

logger.add('handlers.log', format='{time} {level} {message}')

logger.info('Check')