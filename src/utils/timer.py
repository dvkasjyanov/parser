import time

def timer(func):
    '''Декоратор, определяющий время выполнения парсинга.'''
    def _wrapper(*args, **kwargs):
        start = time.time()
        res = func(*args, **kwargs)
        finish = time.time()
        print(f"Время выполнения парсинга: {finish - start:.2f} секунд.")
        return res
    return _wrapper