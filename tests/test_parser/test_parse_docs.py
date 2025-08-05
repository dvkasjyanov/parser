from src.parser.parser import Parser
from examples.w4classes.singleton import Singleton
from utils.config import Config


def test_parse_docs(monkeypatch):
    Singleton._instances.pop(Config, None)

    monkeypatch.setenv('SOURCE_TYPE', 'local')
    monkeypatch.setenv('INPUT_DIR', 'data/test_data/test_extract_all')

# TODO: ДОПИЛИТЬ! Замокать!
