from fastapi import (
    APIRouter,
    Query,
    HTTPException,
    status,
    Path,
    Depends,
)
from typing import List, Optional
from pydantic import BaseModel, Field

from app.film import Film
from app.dao.FilmsDao import FilmDAO
from app.Metier.Services.FilmsService import FilmService

from app.Interface.Securite.roles_films import (
    manager_requis,
    employe_ou_manager_requis,
)

router = APIRouter()

film_dao = FilmDAO()
film_service = FilmService(dao=film_dao)



class FilmCreation(BaseModel):
    id_magasin: int = Field(..., description="ID du magasin propriétaire du film")
    titre: str = Field(..., description="Titre du film")
    genre: str = Field(..., description="Genre du film")
    resume: Optional[str] = Field(None, description="Résumé du film")
    nbr_exemplaire_disponible: int = Field(
        ..., description="Nombre d'exemplaires disponibles"
    )


class FilmModification(BaseModel):
    titre: Optional[str] = Field(None, description="Nouveau titre")
    genre: Optional[str] = Field(None, description="Nouveau genre")
    resume: Optional[str] = Field(None, description="Nouveau résumé")
    nbr_exemplaire_disponible: Optional[int] = Field(
        None,
        description="Nouveau nombre d'exemplaires disponibles",
    )


class DisponibiliteModification(BaseModel):
    nbr_exemplaire_disponible: int = Field(
        ...,
        description="Nombre d'exemplaires disponibles",
    )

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

@router.post(
    "/",
    response_model=Film,
    status_code=status.HTTP_201_CREATED,
    summary="Ajouter un nouveau film au catalogue",
)
async def ajouter_film(
    payload: FilmCreation,
    current_user: dict = Depends(manager_requis),
) -> Film:
    try:
        film = film_service.ajouter_film(
            id_magasin=payload.id_magasin,
            titre=payload.titre,
            genre=payload.genre,
            resume=payload.resume,
            nbr_exemplaire_disponible=payload.nbr_exemplaire_disponible,
        )
        return film
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="données invalides",
        )


@router.put(
    "/{id_film}",
    response_model=Film,
    summary="Modifier les informations d'un film existant",
)
async def modifier_film(
    id_film: int = Path(..., description="ID du film à modifier."),
    payload: FilmModification = ...,
    current_user: dict = Depends(manager_requis),
) -> Film:
    try:
        film = film_service.modifier_film(
            id_film=id_film,
            titre=payload.titre,
            genre=payload.genre,
            resume=payload.resume,
            nbr_exemplaire_disponible=payload.nbr_exemplaire_disponible,
        )
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="données invalides",
        )

    if film is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Film avec ID {id_film} non trouvé.",
        )

    return film


@router.delete(
    "/{id_film}",
    status_code=status.HTTP_200_OK,
    summary="Supprimer un film du catalogue",
)
async def supprimer_film(
    id_film: int = Path(..., description="ID du film à supprimer."),
    current_user: dict = Depends(manager_requis),
):
    supprime = film_service.supprimer_film(id_film)
    if not supprime:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Film avec ID {id_film} non trouvé.",
        )
    return {"message": f"Film {id_film} supprimé (ou archivé) avec succès."}


@router.patch(
    "/{id_film}/disponibilite",
    response_model=Film,
    summary="Modifier uniquement la disponibilité d'un film",
)
async def modifier_disponibilite_film(
    id_film: int = Path(..., description="ID du film à modifier."),
    payload: DisponibiliteModification = ...,
    current_user: dict = Depends(
        employe_ou_manager_requis
    ), 
) -> Film:
    try:
        film = film_service.modifier_disponibilite(
            id_film=id_film,
            nbr_exemplaire_disponible=payload.nbr_exemplaire_disponible,
        )
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="données invalides",
        )

    if film is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Film avec ID {id_film} non trouvé.",
        )

    return film
