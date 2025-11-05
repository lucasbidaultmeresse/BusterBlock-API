from fastapi.testclient import TestClient
import pytest
#from app.Interface.ModèlesRéponses.FilmsRéponses import FilmRéponse
from app.main import app

client = TestClient(app)
