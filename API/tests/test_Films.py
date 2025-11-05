from fastapi.testclient import TestClient
import pytest
from app.Interface.ModelesReponses.FilmsReponses import FilmReponse
from app.main import app

client = TestClient(app)
