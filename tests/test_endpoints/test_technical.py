import pytest

from fastapi.testclient import TestClient
from src.api.server.fast import app


@pytest.fixture
def client():
    with TestClient(app) as c:
        yield c