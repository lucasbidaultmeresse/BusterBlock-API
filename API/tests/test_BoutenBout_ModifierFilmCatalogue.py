from pathlib import Path
from pytest_bdd import scenarios, when, parsers
from tests.Étapes.ÉtapesCommunesFilms import *
from tests.Étapes.ÉtapesCommunesCollections import *


cheminScenarios = Path(__file__).parent / "Fonctionnalités" / "ModifierFilmCatalogue.feature"
scenarios(str(cheminScenarios))


@when("je modifie le film 1 avec des données valides", target_fixture="réponse")
def modifier_film_1_valide(client):
    payload = {
        "id_media": 1,
        "id_magasin": 1,
        "titre": "La guerre des étoiles - Version restaurée",
        "genre": "Science-Fiction",
        "resume": "La bible mais dans l'espace (version restaurée)",
        "nbr_exemplaire_disponible": 10,
    }
    return client.put("/films/1", json=payload)


@when("je modifie le film 1 avec des données invalides", target_fixture="réponse")
def modifier_film_1_invalide(client):
    payload = {
        "id_media": 1,
        "id_magasin": 1,
        "titre": "",
        "genre": "Science-Fiction",
        "resume": "Résumé invalide",
        "nbr_exemplaire_disponible": -5,
    }
    return client.put("/films/1", json=payload)


@when("je modifie le film 999 avec des données valides", target_fixture="réponse")
def modifier_film_inexistant_valide(client):
    payload = {
        "id_media": 999,
        "id_magasin": 1,
        "titre": "Film inexistant",
        "genre": "Action",
        "resume": "Résumé",
        "nbr_exemplaire_disponible": 1,
    }
    return client.put("/films/999", json=payload)


@when("je tente de modifier le film 1", target_fixture="réponse")
def modifier_film_sans_manager(client):
        payload = {
        "id_media": 1,
        "id_magasin": 1,
        "titre": "Titre modifié par utilisateur non manager",
        "genre": "Science-Fiction",
        "resume": "Résumé",
        "nbr_exemplaire_disponible": 3,
    }
    return client.put("/films/1", json=payload)
