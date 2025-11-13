from fastapi.testclient import TestClient
import pytest
from app.main import app
from pytest_bdd import scenarios, given, when, then
from pathlib import Path

client = TestClient(app)

# Scénarios
chemin_scenarios = Path(__file__).parent / "Fonctionnalites" / "SupprimerMagasin.feature"
scenarios(str(chemin_scenarios))

# ---------- GIVEN ----------
@given("un manager", target_fixture="headers")
def manager():
    return {"X-User-Role": "manager"}

@given("un utilisateur qui n’est pas manager", target_fixture="headers")
def utilisateur_normal():
    return {"X-User-Role": "user"}

# ---------- WHEN ----------
@when("il supprime un magasin existant", target_fixture="réponse")
def supprimer_magasin_valide(headers):
    magasin_id = 1
    return client.delete(f"/magasin/{magasin_id}", headers=headers)

@when("il tente de supprimer un magasin lié à un inventaire actif", target_fixture="réponse")
def supprimer_magasin_actif(headers):
    magasin_id = 2
    return client.delete(f"/magasin/{magasin_id}", headers=headers)

@when("il tente de supprimer un magasin sans rôle manager", target_fixture="réponse")
def supprimer_magasin_non_manager(headers):
    magasin_id = 1
    return client.delete(f"/magasin/{magasin_id}", headers=headers)

@when("il tente de supprimer un magasin inexistant", target_fixture="réponse")
def supprimer_magasin_inexistant(headers):
    magasin_id = 9999
    return client.delete(f"/magasin/{magasin_id}", headers=headers)

# ---------- THEN ----------
@then("le magasin est retiré de la liste publique")
def verifier_magasin_supprime(réponse):
    assert réponse.status_code == 200

@then("le système refuse l'opération avec le code 403")
def verifier_refus_403(réponse):
    assert réponse.status_code == 403

@then("le système refuse l'opération avec le code 409")
def verifier_refus_409(réponse):
    assert réponse.status_code == 409

@then("le système renvoie le code 404")
def verifier_code_404(réponse):
    assert réponse.status_code == 404

@then("le code de retour est 200")
def verifier_code_200(réponse):
    assert réponse.status_code == 200
