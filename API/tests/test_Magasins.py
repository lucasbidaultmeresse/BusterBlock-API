from fastapi.testclient import TestClient
import pytest
from app.Interface.ModelesReponses.MagasinsReponses import MagasinReponse
from app.main import app

client = TestClient(app)
