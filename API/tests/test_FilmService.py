import pytest
from app.dao.FilmsDao import FilmDAO
from app.services.FilmsService import FilmService


@pytest.fixture
def service():
    dao = FilmDAO()
    return FilmService(dao=dao)


def test_chercher_films_sans_filtre_retourne_tous_les_films(service):
    films = service.chercher_films()
    assert len(films) == 4
    ids = {film.id_media for film in films}
    assert ids == {1, 2, 3, 4}


def test_chercher_films_par_titre(service):
    films = service.chercher_films(titre="guerre")
    assert len(films) == 1
    assert films[0].id_media == 1
    assert "guerre" in films[0].titre.lower()


def test_chercher_films_par_genre(service):
    films = service.chercher_films(genre="Science-Fiction")
    ids = {film.id_media for film in films}
    assert ids == {1, 3}


def test_obtenir_details_film_existant_sans_magasin(service):
    film = service.obtenir_details_film(id_film=1)
    assert film is not None
    assert film.id_media == 1
    assert film.est_disponible_dans_ce_magasin is None


def test_obtenir_details_film_existant_avec_magasin_disponible(service):
    film = service.obtenir_details_film(id_film=1, id_magasin=101)
    assert film is not None
    assert film.id_media == 1
    assert film.est_disponible_dans_ce_magasin is True


def test_obtenir_details_film_existant_avec_magasin_indisponible(service):
    film = service.obtenir_details_film(id_film=2, id_magasin=101)
    assert film is not None
    assert film.id_media == 2
    assert film.est_disponible_dans_ce_magasin is False


def test_obtenir_details_film_inexistant_retourne_none(service):
    film = service.obtenir_details_film(id_film=999)
    assert film is None