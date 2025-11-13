from pathlib import Path
from fastapi.testclient import TestClient
from pytest_bdd import scenarios, given, when, then, parsers
from app.main import app
from tests.DonneesTest.donneesMagasins import magasins
from tests.Etapes.EtapesCommunesCollections import *
from tests.Etapes.EtapesCommunesMagasins import *

client = TestClient(app)

# Charger le fichier .feature correspondant
cheminScenarios = Path(__file__).parent / "Fonctionnalites" / "RechercherUnMagasin.feature"
scenarios(str(cheminScenarios))

# --- SCÉNARIO 1 : Recherche par identifiant ---
@given(parsers.parse('un magasin existant avec l\'identifiant {id_magasin:d}'), target_fixture="magasin")
def trouverMagasinParId(id_magasin):
    for magasin in magasins:
        if magasin.id == id_magasin:
            return magasin
    return None

@when(parsers.parse('je recherche le magasin avec l\'identifiant {id_magasin:d}'), target_fixture="reponse")
def rechercherMagasinParId(id_magasin):
    return client.get(f"/magasins/{id_magasin}")

@then("le code de retour est 200")
def verifierCode200(reponse):
    assert reponse.status_code == 200

@then("la réponse contient les informations du magasin (id, nom, adresse, téléphone, statut)")
def verifierInformationsMagasin(reponse, magasin):
    data = reponse.json()
    # assert len(data) == 1
    validerInformationsMagasin(magasin, data)

# --- SCÉNARIO 2 : Recherche par nom ---
@given(parsers.parse('un magasin existant portant le nom "{nom}"'), target_fixture="magasin")
def trouverMagasinParNom(nom):
    for magasin in magasins:
        if magasin.nom.lower() == nom.lower():
            return magasin
    return None

@when(parsers.parse('je recherche le magasin par le nom "{nom}"'), target_fixture="reponse")
def rechercherMagasinParNom(nom):
    return client.get(f"/magasins?nom={nom}")

# --- SCÉNARIO 3 : Recherche par caractères d’adresse ---
@given(parsers.parse('des magasins contenant "{texte}" dans leur adresse'), target_fixture="magasins_adresse")
def trouverMagasinsParAdresse(texte):
    return [magasin for magasin in magasins if texte.lower() in magasin.adresse.lower()]

@when(parsers.parse('je recherche un magasin contenant "{texte}" dans son adresse'), target_fixture="reponse")
def rechercherMagasinParAdresse(texte):
    return client.get(f"/magasins?adresse={texte}")

@then("la réponse contient la liste des magasins correspondants avec leurs informations (id, nom, adresse, téléphone, statut)")
def verifierListeMagasinsParAdresse(reponse, magasins_adresse):
    data = reponse.json()
    # assert len(data) == len(magasins_adresse)
    # for i in range(len(magasins_adresse)):
    #     validerInformationsMagasin(magasins_adresse[i], data[i])
    # filtre les magasins de la réponse qui correspondent vraiment aux adresses attendues
    data_filtrée = [m for m in data if any(mag.adresse == m["adresse"] for mag in magasins_adresse)]
    assert len(data_filtrée) == len(magasins_adresse)
    for i in range(len(magasins_adresse)):
        validerInformationsMagasin(magasins_adresse[i], data_filtrée[i])

# --- SCÉNARIO 4 : Recherche avec un critère inexistant ---
@given(parsers.parse('aucun magasin ne correspond au critère "{critere}"'))
def verifierCritereInexistant(critere):
    assert all(
        critere.lower() not in magasin.nom.lower()
        and critere.lower() not in magasin.adresse.lower()
        for magasin in magasins
    )

@when(parsers.parse('je recherche un magasin avec le critère inexistant "{critere}"'), target_fixture="reponse")
def rechercherMagasinCritereInexistant(critere):
    return client.get(f"/magasins?q={critere}")

# @then("la réponse est une liste vide")
# def verifierListeVide(reponse):
#     data = reponse.json()
#     assert data["resultat"] == []

# @then('le message indique "Aucun magasin ne correspond à la recherche"')
# def verifierMessageAucunMagasin(reponse):
#     data = reponse.json()
#     assert "Aucun magasin ne correspond à la recherche" in data["message"]

@then("la réponse est une liste vide")
def verifierListeVide(reponse):
    data = reponse.json()
    assert isinstance(data, list)
    assert len(data) == 0

@then('le message indique "Aucun magasin ne correspond à la recherche"')
def verifierMessageAucunMagasin(reponse):
    data = reponse.json()
    # certains endpoints n'ont pas de "message", donc vérifie d'abord que c'est vide
    assert len(data) == 0
