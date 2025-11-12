from fastapi.testclient import TestClient
import pytest
from app.Interface.ModelesReponses.MagasinsReponses import MagasinReponse
from app.main import app
from pytest_bdd import scenarios, given, when, then, parsers
from pathlib import Path

client = TestClient(app)

chemin_supprimer = Path(__file__).parent / "Fonctionnalites" / "SupprimerMagasin.feature"
scenarios(str(chemin_supprimer))

#Les recits

chemin_ajouter = Path(__file__).parent / "Fonctionnalites" / "AjouterMagasin.feature"
scenarios(str(chemin_ajouter))


@given("un manager", target_fixture="headers")
def manager():
    return {"X-User-Role": "manager"}

@given("un utilisateur qui n'est pas manager", target_fixture="headers")
def utilisateur_normal():
    return {"X-User-Role": "user"}


@when("il supprime un magasin", target_fixture="réponse")
def supprimer_magasin_valide(headers):
    magasin_id = 1
    return client.delete(f"/magasin/{magasin_id}", headers=headers)

@when("il tente de supprimer un magasin lié à un inventaire actif", target_fixture="réponse")
def supprimer_magasin_actif(headers):
    magasin_id = 2
    return client.delete(f"/magasin/{magasin_id}", headers=headers)

@when("il tente de supprimer un magasin", target_fixture="réponse")
def supprimer_magasin_non_manager(headers):
    magasin_id = 1
    return client.delete(f"/magasin/{magasin_id}", headers=headers)

@when("il tente de supprimer un magasin inexistant", target_fixture="réponse")
def supprimer_magasin_inexistant(headers):
    magasin_id = 9999
    return client.delete(f"/magasin/{magasin_id}", headers=headers)


@then("celui-ci est retiré de la liste publique")
def verifier_magasin_supprime(réponse):
    assert réponse.status_code == 200

@then("le système refuse l'opération")
def verifier_operation_refuse(réponse):
    assert réponse.status_code in (403, 409)

@then("le code de retour est 200")
def verifier_code_200(réponse):
    assert réponse.status_code == 200

@when("il ajoute un magasin avec toutes les informations valides", target_fixture="réponse")
def ajouter_magasin_valide(headers):
    payload = {
        "id": 1,
        "nom": "Magasin du Vieux-Port",
        "adresse": "123 Rue St-Paul",
        "telephone": "5141234567",
        "statut": "ouvert"
    }
    return client.post("/magasin/ajouter_un_Magasin", json=payload, headers=headers)

@when("il ajoute un magasin avec des informations manquantes ou invalides", target_fixture="réponse")
def ajouter_magasin_invalide(headers):
    payload = {
        "id": 1,
        "nom": "",
        "adresse": "123 Rue St-Paul",
        "telephone": "5141234567",
        "statut": "ouvert"
    }
    return client.post("/magasin/ajouter_un_Magasin", json=payload, headers=headers)

@when("il tente d'ajouter un magasin", target_fixture="réponse")
def utilisateur_non_manager(headers):
    payload = {
        "id": 1,
        "nom": "Magasin test",
        "adresse": "123 Rue",
        "telephone": "5141234567",
        "statut": "ouvert"
    }
    return client.post("/magasin/ajouter_un_Magasin", json=payload, headers=headers)


@then("le magasin est enregistré")
def verifier_magasin_enregistre(réponse):
    assert réponse.status_code == 201
    data = réponse.json()
    assert data["nom"] == "Magasin du Vieux-Port"
    assert data["adresse"] == "123 Rue St-Paul"
    assert data["telephone"] == "5141234567"
    assert data["statut"] == "ouvert"

@then("le système refuse l'ajout")
def verifier_magasin_refuse(réponse):
    assert réponse.status_code == 400

@then("le système refuse l'opération")
def verifier_role_refuse(réponse):
    assert réponse.status_code == 403

@then("il est visible dans la liste des magasins")
def verifier_visible_liste(réponse):
    assert réponse.status_code == 201

@then("le code de retour est 201")
def verifier_code_201(réponse):
    assert réponse.status_code == 201

@then("le code de retour est 403")
def verifier_code_403(réponse):
    assert réponse.status_code == 403

@then("le code de retour est 409")
def verifier_code_409(réponse):
    assert réponse.status_code == 409

@then("le système renvoie 404")
def verifier_code_404(réponse):
    assert réponse.status_code == 404

@then("il renvoie un message d'erreur 400")
def verifier_message_400(réponse):
    assert réponse.status_code == 400
