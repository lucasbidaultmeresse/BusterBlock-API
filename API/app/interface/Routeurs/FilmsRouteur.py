from fastapi import APIRouter, Query, HTTPException, status, Path
from typing import List, Optional

from app.film import Film
from app.dao.FilmsDao import FilmDAO
from app.services.FilmsService import FilmService

router = APIRouter()

film_dao = FilmDAO()
film_service = FilmService(dao=film_dao)


@router.get(
    "/",
    response_model=List[Film],
    summary="Consulter le répertoire et chercher des films par titre ou genre",
)
async def chercher_films(
    titre: Optional[str] = Query(
        None, description="Titre partiel ou complet du film."
    ),
    genre: Optional[str] = Query(
        None, description="Genre du film pour filtrer la recherche."
    ),
    disponible: Optional[bool] = Query(
        None,
        description=(
            "Filtrer pour n'afficher que les films disponibles (>0) "
            "ou non disponibles (=0)."
        ),
    ),
) -> List[Film]:
    resultats = film_service.chercher_films(
        titre=titre,
        genre=genre,
        disponible=disponible,
    )
    return resultats


@router.get(
    "/details/{id_film}",
    response_model=Film,
    status_code=status.HTTP_200_OK,
    summary="Consulter les détails d'un film et sa disponibilité dans un magasin spécifique",
)
async def consulter_details_film(
    id_film: int = Path(..., description="ID du film à consulter."),
    id_magasin: Optional[int] = Query(
        None, description="ID du magasin pour vérifier la disponibilité."
    ),
) -> Film:

    film_response = film_service.obtenir_details_film(
        id_film=id_film,
        id_magasin=id_magasin,
    )

    if film_response is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Film avec ID {id_film} non trouvé.",
        )

    return film_response
