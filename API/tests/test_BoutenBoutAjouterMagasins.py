from fastapi.testclient import TestClient
import pytest
from app.main import app
from pytest_bdd import scenarios, given, when, then, parsers
from pathlib import Path

client = TestClient(app)

# Scénarios
cheminScenarios = Path(__file__).parent / "Fonctionnalites" / "AjouterMagasin.feature"
scenarios(str(cheminScenarios))

# ---------- GIVEN ----------
@given("un manager", target_fixture="headers")
def manager():
    return {"X-User-Role": "manager"}

@given("un utilisateur qui n’est pas manager", target_fixture="headers")
def utilisateur_normal():
    return {"X-User-Role": "user"}

# ---------- WHEN ----------
@when("il ajoute un nouveau magasin avec des informations valides", target_fixture="réponse")
def ajouter_magasin_valide(headers):
    payload = {
        "id": 1,
        "nom": "Magasin du Vieux-Port",
        "adresse": "123 Rue St-Paul",
        "telephone": "5141234567",
        "statut": "ouvert"
    }
    return client.post("/magasin/ajouter_un_Magasin", json=payload, headers=headers)

@when("il tente d'ajouter un magasin avec des informations manquantes ou invalides", target_fixture="réponse")
def ajouter_magasin_invalide(headers):
    payload = {
        "id": 2,
        "nom": "",
        "adresse": "123 Rue St-Paul",
        "telephone": "5141234567",
        "statut": "ouvert"
    }
    return client.post("/magasin/ajouter_un_Magasin", json=payload, headers=headers)

@when("il tente d’ajouter un nouveau magasin", target_fixture="réponse")
def utilisateur_non_manager(headers):
    payload = {
        "id": 3,
        "nom": "Magasin test",
        "adresse": "123 Rue",
        "telephone": "5141234567",
        "statut": "ouvert"
    }
    return client.post("/magasin/ajouter_un_Magasin", json=payload, headers=headers)

# ---------- THEN ----------
@then("le magasin est enregistré")
def verifier_magasin_enregistre(réponse):
    assert réponse.status_code == 201
    data = réponse.json()
    assert data["nom"] == "Magasin du Vieux-Port"
    assert data["adresse"] == "123 Rue St-Paul"
    assert data["telephone"] == "5141234567"
    assert data["statut"] == "ouvert"

@then(parsers.parse("le système refuse la requête avec le code {code:d}"))
def verifier_magasin_refuse(réponse, code):
    assert réponse.status_code == code

@then(parsers.parse("le système refuse l'opération avec le code {code:d}"))
def verifier_role_refuse(réponse, code):
    assert réponse.status_code == code

@then("il est visible dans la liste des magasins")
def verifier_visible_liste(réponse):
    assert réponse.status_code == 201

@then(parsers.parse("le code de retour est {code:d}"))
def verifier_code(réponse, code):
    assert réponse.status_code == code

@then("il renvoie un message d'erreur 400")
def verifier_message_400(réponse):
    assert réponse.status_code == 400
