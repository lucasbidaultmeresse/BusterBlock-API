# from fastapi.testclient import TestClient
# import pytest
# from app.main import app
# from pytest_bdd import scenarios, given, when, then, parsers
# from pathlib import Path

# client = TestClient(app)

# chemin_supprimer = Path(__file__).parent / "Fonctionnalites" / "SupprimerMagasin.feature"
# chemin_ajouter = Path(__file__).parent / "Fonctionnalites" / "AjouterMagasin.feature"

# scenarios(str(chemin_supprimer))
# scenarios(str(chemin_ajouter))

# # ---------- GIVEN ----------
# @given("un manager", target_fixture="headers")
# def manager():
#     return {"X-User-Role": "manager"}

# @given("un utilisateur qui n'est pas manager", target_fixture="headers")
# def utilisateur_normal():
#     return {"X-User-Role": "user"}

# # ---------- WHEN (Ajouter) ----------
# @when("il ajoute un nouveau magasin avec toutes les informations valides", target_fixture="réponse")
# def ajouter_magasin_valide(headers):
#     payload = {
#         "id": 1,
#         "nom": "Magasin du Vieux-Port",
#         "adresse": "123 Rue St-Paul",
#         "telephone": "5141234567",
#         "status": True  # booléen
#     }
#     return client.post("/magasins", json=payload, headers=headers)

# @when("il ajoute un magasin avec des informations manquantes ou invalides", target_fixture="réponse")
# def ajouter_magasin_invalide(headers):
#     payload = {
#         "id": 2,
#         "nom": "",  # nom vide → invalide
#         "adresse": "123 Rue St-Paul",
#         "telephone": "5141234567",
#         "status": True
#     }
#     return client.post("/magasins", json=payload, headers=headers)

# @when("il tente d'ajouter un nouveau magasin", target_fixture="réponse")
# def utilisateur_non_manager(headers):
#     payload = {
#         "id": 3,
#         "nom": "Magasin test",
#         "adresse": "123 Rue",
#         "telephone": "5141234567",
#         "status": True
#     }
#     return client.post("/magasins", json=payload, headers=headers)

# # ---------- WHEN (Supprimer) ----------
# @when("il supprime un magasin existant", target_fixture="réponse")
# def supprimer_magasin_valide(headers):
#     return client.delete("/magasins/1", headers=headers)

# @when("il tente de supprimer un magasin lié à un inventaire actif", target_fixture="réponse")
# def supprimer_magasin_actif(headers):
#     return client.delete("/magasins/2", headers=headers)

# @when("il tente de supprimer un magasin sans rôle manager", target_fixture="réponse")
# def supprimer_magasin_non_manager(headers):
#     return client.delete("/magasins/1", headers=headers)

# @when("il tente de supprimer un magasin inexistant", target_fixture="réponse")
# def supprimer_magasin_inexistant(headers):
#     return client.delete("/magasins/9999", headers=headers)

# # ---------- THEN ----------
# @then("le magasin est enregistré")
# def verifier_magasin_enregistre(réponse):
#     assert réponse.status_code == 201
#     data = réponse.json()
#     assert data.get("nom") == "Magasin du Vieux-Port"
#     assert data.get("adresse") == "123 Rue St-Paul"
#     assert data.get("telephone") == "5141234567"
#     assert data.get("status") is True  # correspond au booléen

# @then(parsers.parse("le système refuse la requête avec le code {code:d}"))
# def verifier_magasin_refuse(réponse, code):
#     assert réponse.status_code == code

# @then(parsers.parse("le système refuse l'opération avec le code {code:d}"))
# def verifier_operation_refuse(réponse, code):
#     assert réponse.status_code == code

# @then("le magasin est retiré de la liste publique")
# def verifier_magasin_supprime(réponse):
#     assert réponse.status_code == 200

# @then(parsers.parse("le système renvoie le code {code:d}"))
# def verifier_code(réponse, code):
#     assert réponse.status_code == code
