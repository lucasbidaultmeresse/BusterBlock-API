# tests/conftest.py
import pytest
from fastapi.testclient import TestClient
from app.main import app


@pytest.fixture(scope="session")
def app_test():

    return app


@pytest.fixture(scope="session")
def client(app_test):

    return TestClient(app_test)
