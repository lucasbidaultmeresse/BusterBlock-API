from pathlib import Path
from pytest_bdd import scenarios, when
from tests.Étapes.ÉtapesCommunesFilms import *
from tests.Étapes.ÉtapesCommunesCollections import *


cheminScenarios = Path(__file__).parent / "Fonctionnalités" / "AjouterFilm.feature"
scenarios(str(cheminScenarios))


@when("j'ajoute un nouveau film avec des informations valides", target_fixture="réponse")
def ajouter_film_valide(client):
    payload = {
        "id_magasin": 1,
        "titre": "Nouveau film BusterBlock",
        "genre": "Action",
        "resume": "Un tout nouveau film d'action.",
        "nbr_exemplaire_disponible": 5,
    }
    return client.post("/films", json=payload)


@when("j'ajoute un nouveau film avec des informations invalides", target_fixture="réponse")
def ajouter_film_invalide(client):
    payload = {
        "id_magasin": 1,
        "titre": "",
        "genre": "",
        "resume": "Film avec données invalides.",
        "nbr_exemplaire_disponible": -1,
    }
    return client.post("/films", json=payload)
