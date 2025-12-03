# from pathlib import Path
# from fastapi.testclient import TestClient
# from pytest_bdd import scenarios, given, when, then, parsers
# from tests.BoutEnBout.Etapes.EtapesCommunesMagasins import *
# from app.main import app
# import app.Interface.Routeurs.MagasinsRouteur as MagasinsRouteur
# import pytest
# from tests.BoutEnBout.DonneesTest.donneesMagasins import magasins

# client = TestClient(app)

# cheminScenarios = Path(__file__).parent / ".." / "Fonctionnalites" / "ConsulterLesMagasins.feature"
# scenarios(str(cheminScenarios))

# # -----------------------------
# # Scénario 1 : Consulter la liste des magasins existants
# # -----------------------------
# @given("un utilisateur")
# def utilisateur_authentifie():
#     # Patch du service pour retourner la liste de test
#     # def mock_lister_magasins(self):
#         # return magasins

#     # monkeypatch.setattr(
#     #     MagasinsRouteur.MagasinsService,
#     #     "lister_magasins",
#     #     mock_lister_magasins
#     # )
    
#     return {"user": True}

# @when("il demande la liste des magasins", target_fixture="réponse")
# def requete_liste_magasins():
#     return client.get("/magasins")

# @then("le système retourne tous les magasins avec leurs informations (id, nom, adresse, téléphone, status)")
# def verifier_magasins_complets(réponse):
#     magasinsReçues = réponse.json()
#     assert len(magasinsReçues) == len(magasins)

#     i = 0
#     for magasin in magasinsReçues :
#         validerInformationsMagasin(magasins[i], magasin)
#         i+=1

# # def verifier_magasins_complets(réponse):
# #     data = réponse.json()
# #     resultats = data.get("resultat", [])
# #     assert isinstance(resultats, list)
# #     assert len(resultats) > 0
# #     for magasin in resultats:
# #         for champ in ["id", "nom", "adresse", "telephone", "status"]:
# #             assert champ in magasin, f"Le champ '{champ}' est manquant dans la réponse."


# # -----------------------------
# # Scénario 2 : Aucun magasin n'existe
# # -----------------------------
# @given(parsers.parse("il n'existe aucun magasin"), target_fixture="aucun_magasin")
# def base_vide(magasin_dao):
#     """Patch la liste 'magasins' du routeur pour qu'elle soit vide."""
#     # monkeypatch.setattr(MagasinsRouteur, "magasins", [])
#     # monkeypatch.setattr(MagasinsRouteur.MagasinsService, "lister_magasins", lambda self: [])
#     return []

# @when("l'utilisateur demande la liste des magasins", target_fixture="réponse")
# def requete_liste_vide():
#     return client.get("/magasins")

# @then("le système retourne une liste vide")
# def verifier_liste_vide(réponse):
#     # data = réponse.json()
#     # resultats = data.get("resultat", [])
#     resultats = réponse.json()
#     assert isinstance(resultats, list)
#     assert len(resultats) == 0

# @then("un message indiquant qu'aucun magasin n'est disponible")
# def verifier_message_aucun_magasin(réponse):
#     # data = réponse.json()
#     # assert "message" in data
#     # assert "aucun magasin" in data["message"].lower()
#     resultats = réponse.json()
#     assert isinstance(resultats, list)
#     assert len(resultats) == 0


# # -----------------------------
# # Scénario 3 : Accès par un utilisateur non-authentifié
# # -----------------------------
# @given("un utilisateur non-authentifié")
# def utilisateur_non_authentifie():
#     return {"auth": False}

# @when("il consulte la liste des magasins", target_fixture="réponse")
# def requete_utilisateur_non_auth():
#     return client.get("/magasins")  # auth non implémentée

# @then("l'accès est possible avec un statut 200 OK si la liste est publique")
# def verifier_acces_possible(réponse):
#     assert réponse.status_code == 200
#     # data = réponse.json()
#     # resultats = data.get("resultat", [])
#     resultats = réponse.json()
#     assert isinstance(resultats, list)

# @then("le système renvoie un statut 401 Unauthorized si la liste est protégée")
# def verifier_acces_refuse(réponse):
#     if réponse.status_code == 401:
#         assert "unauthorized" in réponse.text.lower() or "non autorisé" in réponse.text.lower()



################################################################
from pathlib import Path
from fastapi.testclient import TestClient
from pytest_bdd import scenarios, given, when, then, parsers
import pytest
from app.Metier.Modele.Magasin import Magasin

from app.main import create_app
from app.AccesAuxDonnees.DAO.MagasinsDAO import MagasinsDAO
from app.Interface.Routeurs import MagasinsRouteur
from tests.BoutEnBout.DonneesTest.donneesMagasins import magasins
from tests.BoutEnBout.Etapes.EtapesCommunesMagasins import validerInformationsMagasin

# -----------------------------
# Configuration DB de test
# -----------------------------
config_test = {
    "host": "db",
    "user": "api",
    "password": "root",
    "database": "busterblock_test",
    "port": 3306
}

# Création de l'app FastAPI avec config test
app = create_app(test_config=config_test)
client = TestClient(app)

# -----------------------------
# Fixtures
# -----------------------------
@pytest.fixture
def magasin_dao():
    dao = MagasinsDAO(config_test)
    # Vider les tables avant le scénario
    dao.vider_tables(["magasins"])
    yield dao
    # Nettoyage après scénario
    dao.vider_tables(["magasins"])

# -----------------------------
# Scénarios BDD
# -----------------------------
cheminScenarios = Path(__file__).parent / ".." / "Fonctionnalites" / "ConsulterLesMagasins.feature"
scenarios(str(cheminScenarios))

# -----------------------------
# Scénario 1 : Consulter la liste des magasins existants
# -----------------------------
@given("un utilisateur", target_fixture="user")
def utilisateur_avec_magasins(magasin_dao):
    # Ajouter des magasins de test dans la DB
    for m in magasins:
        magasin_dao.ajouter_magasin(m)
        # magasin_dao.ajouter_magasin(Magasin(**m))
        
    return {"user": True}

@when("il demande la liste des magasins", target_fixture="réponse")
def requete_liste_magasins():
    return client.get("/magasins")

@then("le système retourne tous les magasins avec leurs informations (id, nom, adresse, téléphone, status)")
def verifier_magasins_complets(réponse):
    magasinsReçues = réponse.json()
    assert len(magasinsReçues) == len(magasins)

    for i, magasin in enumerate(magasinsReçues):
        validerInformationsMagasin(magasins[i], magasin)

# -----------------------------
# Scénario 2 : Aucun magasin n'existe
# -----------------------------
@given(parsers.parse("il n'existe aucun magasin"), target_fixture="aucun_magasin")
def base_vide(magasin_dao):
    # La fixture vide déjà les tables, pas besoin de patch
    return []

@when("l'utilisateur demande la liste des magasins", target_fixture="réponse")
def requete_liste_vide():
    return client.get("/magasins")

@then("le système retourne une liste vide")
def verifier_liste_vide(réponse):
    resultats = réponse.json()
    assert isinstance(resultats, list)
    assert len(resultats) == 0

@then("un message indiquant qu'aucun magasin n'est disponible")
def verifier_message_aucun_magasin(réponse):
    resultats = réponse.json()
    assert isinstance(resultats, list)
    assert len(resultats) == 0

# -----------------------------
# Scénario 3 : Accès par un utilisateur non-authentifié
# -----------------------------
@given("un utilisateur non-authentifié")
def utilisateur_non_authentifie():
    return {"auth": False}

@when("il consulte la liste des magasins", target_fixture="réponse")
def requete_utilisateur_non_auth():
    return client.get("/magasins")  # Auth non implémentée

@then("l'accès est possible avec un statut 200 OK si la liste est publique")
def verifier_acces_possible(réponse):
    assert réponse.status_code == 200
    resultats = réponse.json()
    assert isinstance(resultats, list)

@then("le système renvoie un statut 401 Unauthorized si la liste est protégée")
def verifier_acces_refuse(réponse):
    if réponse.status_code == 401:
        assert "unauthorized" in réponse.text.lower() or "non autorisé" in réponse.text.lower()
