from src.utils.singleton import Singleton


def test_sigleton(reset_singleton_instances):
    from utils.config import Config

    a = Config()
    b = Config()

    assert a is b