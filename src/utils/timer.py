import time

def timer(func):
    '''Декоратор, определяющий время выполнения функции.'''
    def _wrapper(*args, **kwargs):
        start = time.time()
        res = func(*args, **kwargs)
        finish = time.time()
        print(f"Время выполнения функции: {finish - start:.3f} секунд.")
        return res
    return _wrapper