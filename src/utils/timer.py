import time
from loguru import logger


def timer(func: callable):
    '''Декоратор, определяющий время выполнения функции.'''
    def _wrapper(*args, **kwargs):
        start = time.time()
        res = func(*args, **kwargs)
        finish = time.time()
        elapsed = finish - start
        logger.info(f"Время выполнения функции: {elapsed:.3f} секунд.")
        return res, elapsed
    return _wrapper