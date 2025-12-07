from pathlib import Path
from pytest_bdd import scenarios, when
from tests.Étapes.ÉtapesCommunesFilms import *
from tests.Étapes.ÉtapesCommunesCollections import *


cheminScenarios = Path(__file__).parent / "Fonctionnalités" / "ModifierDisponibiliteFilm.feature"
scenarios(str(cheminScenarios))


@when("je modifie la disponibilité du film 1 avec une valeur valide", target_fixture="réponse")
def modifier_disponibilite_valide(client):
    payload = {
        "nbr_exemplaire_disponible": 7,
    }
    return client.patch("/films/1/disponibilite", json=payload)


@when("je modifie la disponibilité du film 1 avec une valeur invalide", target_fixture="réponse")
def modifier_disponibilite_invalide(client):
    payload = {
        "nbr_exemplaire_disponible": -10,
    }
    return client.patch("/films/1/disponibilite", json=payload)


@when("je tente de modifier la disponibilité du film 1", target_fixture="réponse")
def modifier_disponibilite_sans_droit(client):
    payload = {
        "nbr_exemplaire_disponible": 3,
    }
    return client.patch("/films/1/disponibilite", json=payload)
