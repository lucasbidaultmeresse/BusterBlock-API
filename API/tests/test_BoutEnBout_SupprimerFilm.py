from pathlib import Path
from pytest_bdd import scenarios, when
from tests.Étapes.ÉtapesCommunesFilms import *
from tests.Étapes.ÉtapesCommunesCollections import *


cheminScenarios = Path(__file__).parent / "Fonctionnalités" / "SupprimerFilm.feature"
scenarios(str(cheminScenarios))


@when("je supprime le film 1", target_fixture="réponse")
def supprimer_film_1(client):
    return client.delete("/films/1")


@when("je supprime le film 999", target_fixture="réponse")
def supprimer_film_inexistant(client):
    return client.delete("/films/999")


@when("je tente de supprimer le film 1", target_fixture="réponse")
def supprimer_film_sans_manager(client):
    return client.delete("/films/1")
