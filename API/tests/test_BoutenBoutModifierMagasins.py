from fastapi.testclient import TestClient
from app.main import app
import pytest
from pytest_bdd import scenarios, given, when, then, parsers
from pathlib import Path

client = TestClient(app)
chemin_scenarios = Path(__file__).parent / "Fonctionnalites" / "ModifierMagasin.feature"
scenarios(str(chemin_scenarios))


# Les scenarios
@given("un manager", target_fixture="headers")
def manager():
    return {"X-User-Role": "manager"}

@given("un utilisateur qui n'est pas manager", target_fixture="headers")
def utilisateur_normal():
    return {"X-User-Role": "user"}

@given("un magasin inexistant", target_fixture="magasin_id")
def magasin_inexistant():
    return 999

@when("il modifie un magasin avec des informations valides", target_fixture="réponse")
def modifier_magasin_valide(headers):
    payload = {
        "nom": "Magasin modifié",
        "adresse": "Nouvelle adresse",
        "telephone": "5145555555",
        "statut": "ouvert"
    }
    return client.put("/magasin/1", json=payload, headers=headers)

@when("il tente de modifier un magasin avec des informations invalides", target_fixture="réponse")
def modifier_magasin_invalide(headers):
    payload = {
        "nom": "",
        "adresse": "",
        "telephone": "5145555555",
        "statut": "ouvert"
    }
    return client.put("/magasin/1", json=payload, headers=headers)

@when("il tente de modifier un magasin", target_fixture="réponse")
def modifier_magasin_sans_role(headers):
    payload = {
        "nom": "Nom test",
        "adresse": "Adresse test",
        "telephone": "5145555555",
        "statut": "ouvert"
    }
    return client.put("/magasin/1", json=payload, headers=headers)

@when("un manager ou un employé tente de le modifier", target_fixture="réponse")
def when_modifier_magasin_inexistant(magasin_id):
    headers = {"X-User-Role": "manager"}
    payload = {
        "nom": "Nom test",
        "adresse": "Adresse test",
        "telephone": "5145555555",
        "statut": "ouvert"
    }
    return client.put(f"/magasin/{magasin_id}", json=payload, headers=headers)

@then("les modifications sont enregistrées et reflétées dans la liste des magasins")
def verifier_modifications(réponse):
    assert réponse.status_code == 200
    data = réponse.json()
    assert data["magasin"]["nom"] == "Magasin modifié"

@then(parsers.parse("le système refuse la modification avec le code {code:d}"))
def verifier_refus_modification(réponse, code):
    assert réponse.status_code == code

@then(parsers.parse("le système refuse l'opération avec le code {code:d}"))
def verifier_refus_role(réponse, code):
    assert réponse.status_code == code

@then(parsers.parse("le système renvoie le code {code:d}"))
def verifier_magasin_inexistant(réponse, code):
    assert réponse.status_code == code
