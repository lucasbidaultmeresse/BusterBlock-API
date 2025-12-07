from typing import List, Optional
from app.film import Film


class FilmDAO:

    def __init__(self) -> None:
        self._films: List[Film] = [
            Film(
                id_media=1,
                titre="La guerre des étoiles",
                genre="Science-Fiction",
                nbr_exemplaire_disponible=5,
                resume="La bible mais dans l'espace",
            ),
            Film(
                id_media=2,
                titre="Indiana Jones et la Dernière Croisade",
                genre="Aventure",
                nbr_exemplaire_disponible=0,
                resume="Chasse au trésor",
            ),
            Film(
                id_media=3,
                titre="Blade Runner",
                genre="Science-Fiction",
                nbr_exemplaire_disponible=1,
                resume="Un détective recherche des réplicants",
            ),
            Film(
                id_media=4,
                titre="Taxi Driver",
                genre="Drame",
                nbr_exemplaire_disponible=3,
                resume="Un vétéran dérangé",
            ),
        ]
        self._inventaire_magasin = [
            (1, 101, 3),
            (1, 102, 2),
            (3, 101, 1),
            (4, 102, 3),
            (2, 101, 0),
        ]


    def lister_films(
        self,
        titre: Optional[str] = None,
        genre: Optional[str] = None,
        disponible: Optional[bool] = None,
    ) -> List[Film]:
        resultats = self._films

        if titre:
            titre_lower = titre.lower()
            resultats = [
                film for film in resultats if titre_lower in film.titre.lower()
            ]

        if genre:
            genre_lower = genre.lower()
            resultats = [
                film for film in resultats if genre_lower == film.genre.lower()
            ]

        if disponible is True:
            resultats = [
                film for film in resultats if film.nbr_exemplaire_disponible > 0
            ]
        elif disponible is False:
            resultats = [
                film for film in resultats if film.nbr_exemplaire_disponible == 0
            ]

        return resultats

    def obtenir_film_par_id(self, id_film: int) -> Optional[Film]:
        return next(
            (film for film in self._films if film.id_media == id_film),
            None,
        )

    def verifier_disponibilite(self, id_film: int, id_magasin: int) -> bool:
        inventaire = next(
            (
                item
                for item in self._inventaire_magasin
                if item[0] == id_film and item[1] == id_magasin
            ),
            None,
        )

        if inventaire is None:
            return False

        _, _, nb_exemplaires = inventaire
        return nb_exemplaires > 0

    def ajouter_film(
        self,
        titre: str,
        genre: str,
        resume: Optional[str],
        nbr_exemplaire_disponible: int,
    ) -> Film:
        if self._films:
            nouveau_id = max(f.id_media for f in self._films) + 1
        else:
            nouveau_id = 1

        film = Film(
            id_media=nouveau_id,
            titre=titre,
            genre=genre,
            resume=resume,
            nbr_exemplaire_disponible=nbr_exemplaire_disponible,
        )
        self._films.append(film)
        return film

    def modifier_film(
        self,
        id_film: int,
        titre: Optional[str] = None,
        genre: Optional[str] = None,
        resume: Optional[str] = None,
        nbr_exemplaire_disponible: Optional[int] = None,
    ) -> Optional[Film]:
        film = self.obtener_film_par_id(id_film=id_film) if hasattr(self, "obtener_film_par_id") else self.obtenir_film_par_id(id_film)

        if film is None:
            return None

        if titre is not None:
            film.titre = titre
        if genre is not None:
            film.genre = genre
        if resume is not None:
            film.resume = resume
        if nbr_exemplaire_disponible is not None:
            film.nbr_exemplaire_disponible = nbr_exemplaire_disponible

        return film

    def supprimer_film(self, id_film: int) -> bool:
        film = self.obtenir_film_par_id(id_film)
        if film is None:
            return False

        self._films = [f for f in self._films if f.id_media != id_film]
        self._inventaire_magasin = [
            item for item in self._inventaire_magasin if item[0] != id_film
        ]
        return True

    def modifier_disponibilite(
        self,
        id_film: int,
        nbr_exemplaire_disponible: int,
    ) -> Optional[Film]:
        film = self.obtenir_film_par_id(id_film)
        if film is None:
            return None

        film.nbr_exemplaire_disponible = nbr_exemplaire_disponible
        return film
