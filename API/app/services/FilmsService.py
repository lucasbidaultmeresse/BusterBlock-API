from typing import List, Optional
from app.film import Film
from app.dao.FilmsDao import FilmDAO


class FilmService:

    def __init__(self, dao: Optional[FilmDAO] = None) -> None:
        self._dao = dao or FilmDAO()

    def chercher_films(
        self,
        titre: Optional[str] = None,
        genre: Optional[str] = None,
        disponible: Optional[bool] = None,
    ) -> List[Film]:
        return self._dao.lister_films(
            titre=titre,
            genre=genre,
            disponible=disponible,
        )

    def obtenir_details_film(
        self,
        id_film: int,
        id_magasin: Optional[int] = None,
    ) -> Optional[Film]:
        film = self._dao.obtenir_film_par_id(id_film)
        if not film:
            return None

        film_response = film.model_copy()

        if id_magasin is not None:
            est_disponible = self._dao.verifier_disponibilite(id_film, id_magasin)
            film_response.est_disponible_dans_ce_magasin = est_disponible

        return film_response
