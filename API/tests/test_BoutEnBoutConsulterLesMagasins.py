from pathlib import Path
from fastapi.testclient import TestClient
from pytest_bdd import scenarios, given, when, then, parsers

from app.main import app
from tests.Etapes.EtapesCommunesCollections import *
from tests.Etapes.EtapesCommunesMagasins import *

# Import du routeur pour patcher la variable 'magasins'
import app.Interface.Routeurs.MagasinsRouteur as MagasinsRouteur

import pytest

client = TestClient(app)

# Charger le fichier .feature correspondant
cheminScenarios = Path(__file__).parent / "Fonctionnalites" / "ConsulterLesMagasins.feature"
scenarios(str(cheminScenarios))

# Scénario 1 : Consulter la liste des magasins existants
@given("un utilisateur")
def utilisateur_authentifie():
    return {"user": True}

@when("il demande la liste des magasins", target_fixture="réponse")
def requete_liste_magasins():
    response = client.get("/magasins")
    return response

@then("le système retourne tous les magasins avec leurs informations (id, nom, adresse, téléphone, status)")
def verifier_magasins_complets(réponse):
    response = réponse
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0
    for magasin in data:
        for champ in ["id", "nom", "adresse", "telephone", "status"]:
            assert champ in magasin, f"Le champ '{champ}' est manquant dans la réponse."

# Scénario 2 : Aucun magasin n'existe
@given(parsers.parse("qu'il n'existe aucun magasin"), target_fixture="aucun_magasin")
def base_vide(monkeypatch):
    """Patch la liste 'magasins' du routeur pour qu'elle soit vide."""
    monkeypatch.setattr(MagasinsRouteur, "magasins", [])
    return []

@when("l'utilisateur demande la liste des magasins", target_fixture="réponse")
def requete_liste_vide():
    response = client.get("/magasins")
    return response

@then("le système retourne une liste vide")
def verifier_liste_vide(réponse):
    response = réponse
    assert response.status_code == 200
    data = response.json()
    # L'endpoint peut retourner une liste vide ou {"message": "...", "magasins": []}
    if isinstance(data, list):
        assert len(data) == 0
    elif isinstance(data, dict):
        assert "magasins" in data
        assert len(data["magasins"]) == 0

@then("un message indiquant qu'aucun magasin n'est disponible")
def verifier_message_aucun_magasin(réponse):
    response = réponse
    data = response.json()
    if isinstance(data, dict):
        assert "message" in data
        assert "aucun magasin" in data["message"].lower()
    else:
        assert "aucun magasin" in response.text.lower()

# Scénario 3 : Accès par un utilisateur non-authentifié
@given("un utilisateur non-authentifié")
def utilisateur_non_authentifie():
    return {"auth": False}

@when("il consulte la liste des magasins", target_fixture="réponse")
def requete_utilisateur_non_auth():
    response = client.get("/magasins/public")  # endpoint public
    return response

@then("l'accès est possible avec un statut 200 OK si la liste est publique")
def verifier_acces_possible(réponse):
    response = réponse
    assert response.status_code in [200, 401]
    if response.status_code == 200:
        data = response.json()
        assert isinstance(data, list)

@then("le système renvoie un statut 401 Unauthorized si la liste est protégée")
def verifier_acces_refuse(réponse):
    response = réponse
    if response.status_code == 401:
        assert "unauthorized" in response.text.lower() or "non autorisé" in response.text.lower()
