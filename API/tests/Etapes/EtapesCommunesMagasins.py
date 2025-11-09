import pytest
from pytest_bdd import given, when, then, parsers
from tests.DonneesTest.donneesMagasins import magasins
from app.main import app
from fastapi.testclient import TestClient

client = TestClient(app)

# GIVEN
@given("un utilisateur", target_fixture="utilisateur")
def utilisateur_authentifie():
    """Simule un utilisateur authentifié."""
    return {"user": True}


@given("qu il n existe aucun magasin", target_fixture="aucun_magasin")
def aucun_magasin():
    """Simule le cas où aucun magasin n'existe."""
    return True  # Flag pour indiquer l'absence de magasins


@given("un utilisateur non-authentifié", target_fixture="utilisateur_non_auth")
def utilisateur_non_authentifie():
    """Simule un utilisateur non authentifié."""
    return {"user": False}


# WHEN
@when("il demande la liste des magasins", target_fixture="réponse")
#@when("l'utilisateur demande la liste des magasins", target_fixture="réponse")
#@when("il consulte la liste des magasins", target_fixture="réponse")
def obtenir_liste_magasins(utilisateur=None, utilisateur_non_auth=None, aucun_magasin=None):
    """Appelle l’endpoint pour obtenir la liste des magasins selon le contexte."""
    headers = {}
    if utilisateur and utilisateur.get("user"):
        headers["Authorization"] = "Bearer token-factice"

    # Endpoint simulé pour aucun magasin
    if aucun_magasin:
        response = client.get("/magasins_empty", headers=headers)
    else:
        response = client.get("/magasins", headers=headers)

    return response


# THEN
@then("le système retourne tous les magasins avec leurs informations (id, nom, adresse, téléphone, status)")
def verifier_magasins_complets(réponse):
    """Vérifie que la réponse contient la liste complète des magasins."""
    data = réponse.json()
    assert isinstance(data, list), "La réponse doit être une liste."
    assert len(data) > 0, "La liste des magasins ne doit pas être vide."
    for magasin in data:
        for champ in ["id", "nom", "adresse", "telephone", "status"]:
            assert champ in magasin, f"Le champ '{champ}' est manquant dans la réponse."


@then("le système retourne une liste vide")
def verifier_liste_vide(réponse):
    """Vérifie que la liste retournée est vide."""
    data = réponse.json()
    assert data["magasins"] == [], "La liste des magasins devrait être vide."


@then("un message indiquant qu'aucun magasin n'est disponible")
def verifier_message_absence(réponse):
    """Vérifie que le message d’absence est présent."""
    data = réponse.json()
    assert "aucun magasin" in data["message"].lower(), "Le message attendu est manquant ou incorrect."


@then("l'accès est possible avec un statut 200 OK si la liste est publique")
def verifier_acces_public(réponse):
    """Vérifie qu’un utilisateur non-authentifié peut accéder à la liste publique."""
    assert réponse.status_code in [200, 401], f"Statut inattendu: {réponse.status_code}"
    if réponse.status_code == 200:
        assert isinstance(réponse.json(), list), "Le contenu doit être une liste de magasins si la liste est publique."


@then("le système renvoie un statut 401 Unauthorized si la liste est protégée")
def verifier_refus_acces(réponse):
    """Vérifie que l’accès est refusé à un utilisateur non-authentifié."""
    assert réponse.status_code == 401, f"Le statut devrait être 401, obtenu {réponse.status_code}"