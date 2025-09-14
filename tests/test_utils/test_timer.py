import io
import pytest
from loguru import logger

from src.utils.timer import timer


@pytest.mark.parametrize(
    "fake_start, fake_finish", 
    [
        (10.2, 11.3),
        (4.6, 11.8),
        (3.5, 12.26),
    ],
)
def test_timer(monkeypatch, fake_start, fake_finish):
    fake_time_stack = [fake_start, fake_finish]

    def fake_time():
        return fake_time_stack.pop(0)
    
    monkeypatch.setattr("time.time", fake_time)

    # Перехватываем вывод loguru в строковый буфер
    log_stream = io.StringIO()
    logger.remove()  # Убираем текущие обработчики
    logger.add(log_stream, level="INFO")

    @timer
    def my_func():
        print('OK')

    res, elapsed = my_func()
    logs = log_stream.getvalue()

    assert elapsed == fake_finish - fake_start
    assert "Время выполнения функции" in logs, f"Лог не найден. Логи: {logs}"

