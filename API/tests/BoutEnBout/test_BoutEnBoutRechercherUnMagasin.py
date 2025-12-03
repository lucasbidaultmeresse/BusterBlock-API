from pathlib import Path
from fastapi.testclient import TestClient
from pytest_bdd import scenarios, given, when, then, parsers
from app.main import app
from tests.DonneesTest.donneesMagasins import magasins
from tests.BoutEnBout.Etapes.EtapesCommunesMagasins import validerInformationsMagasin
import pytest
from app.Metier.Services.MagasinsService import MagasinsService
from app.main import create_app
from app.AccesAuxDonnees.DAO.MagasinsDAO import MagasinsDAO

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

cheminScenarios = Path(__file__).parent / ".." / "Fonctionnalites" / "RechercherUnMagasin.feature"
scenarios(str(cheminScenarios))

@pytest.fixture
def magasin_dao():
    dao = MagasinsDAO(config_test)
    dao.vider_tables(["magasins"])
    yield dao
    dao.vider_tables(["magasins"])


# Scénario 1 : Recherche par identifiant
@given(parsers.parse('un magasin existant avec l\'identifiant {id_magasin:d}'), target_fixture="magasin")
def trouverMagasinParId(id_magasin,magasin_dao):
    # for magasin in magasins:
    #     if magasin.id == id_magasin:
    #         return magasin
    # return None
    magasin = next(m for m in magasins if m.id == id_magasin)
    magasin_dao.ajouter_magasin(magasin)
    return magasin

@when(parsers.parse('je recherche le magasin avec l\'identifiant {id_magasin:d}'), target_fixture="reponse")
def rechercherMagasinParId(id_magasin):
    return client.get(f"/magasins/{id_magasin}")

@then("le code de retour est 200")
def verifierCode200(reponse):
    assert reponse.status_code == 200

@then("la réponse contient les informations du magasin (id, nom, adresse, téléphone, statut)")
def verifierInformationsMagasin(reponse, magasin):
    data = reponse.json()
    # resultats = data.get("resultat", [])
    # assert len(resultats) == 1
    validerInformationsMagasin(magasin, data)


# Scénario 2 : Recherche par nom
@given(parsers.parse('un magasin existant portant le nom "{nom}"'), target_fixture="magasin")
def trouverMagasinParNom(nom):
    for magasin in magasins:
        if magasin.nom.lower() == nom.lower():
            return magasin
    return None

@when(parsers.parse('je recherche le magasin par le nom "{nom}"'), target_fixture="reponse")
def rechercherMagasinParNom(nom):
    return client.get(f"/magasins?nom={nom}")

@then("la réponse contient les informations du magasin (id, nom, adresse, téléphone, statut)")
def verifierMagasinParNom(reponse, magasin):
    data = reponse.json()
    # resultats = data.get("resultat", [])
    # assert len(resultats) == 1, "Un seul magasin doit être retourné"
    # validerInformationsMagasin(magasin, resultats[0])
    # data est directement un objet magasin ou None
    assert data is not None, "Le magasin doit exister"
    validerInformationsMagasin(magasin, data)


# Scénario 3 : Recherche par texte d’adresse
@given(parsers.parse('des magasins contenant "{texte}" dans leur adresse'), target_fixture="magasins_adresse")
def trouverMagasinsParAdresse(texte):
    return [m for m in magasins if texte.lower() in m.adresse.lower()]

@when(parsers.parse('je recherche un magasin contenant "{texte}" dans son adresse'), target_fixture="reponse")
def rechercherMagasinParAdresse(texte):
    return client.get(f"/magasins?adresse={texte}")

@then("la réponse contient la liste des magasins correspondants avec leurs informations (id, nom, adresse, téléphone, statut)")
def verifierListeMagasinsParAdresse(reponse, magasins_adresse):
    data = reponse.json()
    resultats = data.get("resultat", [])
    assert len(resultats) == len(magasins_adresse), "Le nombre de magasins retournés doit correspondre"
    for idx, magasin in enumerate(magasins_adresse):
        validerInformationsMagasin(magasin, resultats[idx])


# Scénario 4 : Recherche avec un critère inexistant
@given(parsers.parse('aucun magasin ne correspond au critère "{critere}"'))
def verifierCritereInexistant(critere):
    assert all(
        critere.lower() not in m.nom.lower()
        and critere.lower() not in m.adresse.lower()
        for m in magasins
    )

@when(parsers.parse('je recherche un magasin avec le critère inexistant "{critere}"'), target_fixture="reponse")
def rechercherMagasinCritereInexistant(critere):
    return client.get(f"/magasins?nom={critere}")

@then("le résultat est une liste vide")
def verifierListeVide(reponse):
    data = reponse.json()
    resultats = data.get("resultat", [])
    assert resultats == [], "La liste doit être vide"

@then('le message indique "Aucun magasin ne correspond à la recherche"')
def verifierMessageAucunMagasin(reponse):
    data = reponse.json()
    assert data.get("message") == "Aucun magasin ne correspond à la recherche"
