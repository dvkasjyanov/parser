import pytest
from llm.llm_client import NeuralClient
from tests.helpers import MockConfig

class DummyClient(NeuralClient):
    def send_request(self, messages):
        return {"message": {"content": "match_score=0.85"}}
    
config = MockConfig()

def test_get_match_score_ok():
    nn = DummyClient(config)
    score = nn.get_match_score("some CV text", "vacancy info")
    assert isinstance(score, float)
    assert 0 <= score <= 1
    assert score == 0.85

def test_get_match_score_bad_format():
    class BadClient(NeuralClient):
        def send_request(self, messages):
            return {"message": {"content": "no number here"}}

    nn = BadClient(config)
    score = nn.get_match_score("cv", "vacancy")
    assert score == 0.0

def test_get_match_score_none_response():
    class NoneClient(NeuralClient):
        def send_request(self, messages):
            return None

    nn = NoneClient(config)
    score = nn.get_match_score("cv", "vacancy")
    assert score == 0.0