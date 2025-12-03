import pytest
from pytest_bdd import given, then, parsers
from tests.DonnéesTest.donnéesFilms import films  # même si on ne les compare pas 1:1 pour l'instant


@given(parsers.parse("un film existant avec l'identifiant {id_film:d}"), target_fixture="filmAttendu")
def documenterFilmParId(id_film):
    for film in films:
        if film.id == id_film:
            return film
    raise AssertionError(f"Aucun film avec l'id {id_film} dans les données de test.")


@given(parsers.parse("aucun film existant avec l'identifiant {id_film:d}"))
def filmInexistant(id_film):
    pass


@given(parsers.parse("un film existant avec l'identifiant 1 disponible dans le magasin 101"))
def filmDisponibleMagasin():
    pass


@given(parsers.parse("un film existant avec l'identifiant 2 dans le magasin 101 sans exemplaire disponible"))
def filmIndisponibleMagasin():
    pass


@given("des films existent dans le système")
def desFilmsExistent():
    pass


def validerInformationFilm(filmRecu):
    champs_obligatoires = [
        "id_media",
        "titre",
        "genre",
        "nbr_exemplaire_disponible",
    ]
    for champ in champs_obligatoires:
        assert champ in filmRecu, f"Le champ '{champ}' est manquant dans la réponse: {filmRecu}"


@then("la réponse contient les informations détaillées du film")
def verifierInformationFilm(réponse):
    filmRecu = réponse.json()
    validerInformationFilm(filmRecu)


@then("la réponse contient au moins un film")
def verifierAuMoinsUnFilm(réponse):
    filmsRecus = réponse.json()
    assert isinstance(filmsRecus, list)
    assert len(filmsRecus) > 0


@then("la liste des films retournée est vide")
def verifierListeVide(réponse):
    filmsRecus = réponse.json()
    assert isinstance(filmsRecus, list)
    assert len(filmsRecus) == 0


@then(parsers.parse('tous les films retournés ont le genre "{genre}"'))
def verifierGenreFilms(genre, réponse):
    filmsRecus = réponse.json()
    for film in filmsRecus:
        assert film["genre"] == genre


@then("le film est indiqué comme disponible dans ce magasin")
def verifierDisponibleMagasin(réponse):
    filmRecu = réponse.json()
    assert filmRecu["est_disponible_dans_ce_magasin"] is True


@then("le film est indiqué comme non disponible dans ce magasin")
def verifierNonDisponibleMagasin(réponse):
    filmRecu = réponse.json()
    assert filmRecu["est_disponible_dans_ce_magasin"] is False
