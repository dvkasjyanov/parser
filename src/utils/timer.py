import time

def timer(func):
    '''Декоратор, определяющий время выполнения функции.'''
    def _wrapper(*args, **kwargs):
        start = time.time()
        res = func(*args, **kwargs)
        finish = time.time()
        elapsed = finish - start
        print(f"Время выполнения функции: {elapsed:.3f} секунд.")
        return res, elapsed
    return _wrapper