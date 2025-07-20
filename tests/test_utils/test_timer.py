import pytest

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

    @timer
    def my_func():
        print('OK')


    res, elapsed = my_func()
    assert elapsed == fake_finish - fake_start