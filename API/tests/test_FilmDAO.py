import pytest
from app.dao.FilmsDao import FilmDAO


@pytest.fixture
def dao():
    """Fixture qui fournit un FilmDAO neuf pour chaque test."""
    return FilmDAO()


def test_lister_films_sans_filtre_retourne_tous_les_films(dao):
    films = dao.lister_films()
    assert len(films) == 4

    ids = {film.id_media for film in films}
    assert ids == {1, 2, 3, 4}


def test_lister_films_filtre_par_titre_partiel(dao):
    films = dao.lister_films(titre="guerre")
    assert len(films) == 1
    assert films[0].id_media == 1
    assert "guerre" in films[0].titre.lower()


def test_lister_films_filtre_par_genre(dao):
    films = dao.lister_films(genre="Science-Fiction")
    ids = {film.id_media for film in films}
    assert ids == {1, 3}


def test_lister_films_filtre_par_disponible_true(dao):
    films = dao.lister_films(disponible=True)
    ids = {film.id_media for film in films}
    assert ids == {1, 3, 4}
    assert all(film.nbr_exemplaire_disponible > 0 for film in films)


def test_lister_films_filtre_par_disponible_false(dao):
    films = dao.lister_films(disponible=False)
    ids = [film.id_media for film in films]
    assert ids == [2]


def test_obtenir_film_par_id_existant(dao):
    film = dao.obtenir_film_par_id(1)
    assert film is not None
    assert film.id_media == 1
    assert film.titre == "La guerre des étoiles"


def test_obtenir_film_par_id_inexistant(dao):
    film = dao.obtenir_film_par_id(999)
    assert film is None


def test_verifier_disponibilite_film_disponible_dans_magasin(dao):
    est_dispo = dao.verifier_disponibilite(id_film=1, id_magasin=101)
    assert est_dispo is True


def test_verifier_disponibilite_film_indisponible_dans_magasin(dao):
    est_dispo = dao.verifier_disponibilite(id_film=2, id_magasin=101)
    assert est_dispo is False


def test_verifier_disponibilite_aucune_entree_inventaire(dao):
    est_dispo = dao.verifier_disponibilite(id_film=1, id_magasin=999)
    assert est_dispo is False
