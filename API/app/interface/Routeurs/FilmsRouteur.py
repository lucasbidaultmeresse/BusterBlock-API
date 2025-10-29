from fastapi import APIRouter, Query, HTTPException, status, Path
from typing import List, Optional
from datetime import date
from ...film import Film

router = APIRouter()

MOCK_FILMS: List[Film] = [
    Film(id_media=1, titre='La guerre des étoiles', genre='Science-Fiction', nbr_exemplaire_disponible=5, resume="La bible mais dans l'espace"), 
    Film(id_media=2, titre='Indiana Jones et la Dernière Croisade', genre='Aventure', nbr_exemplaire_disponible=0, resume="Chasse au trésor"), 
    Film(id_media=3, titre='Blade Runner', genre='Science-Fiction', nbr_exemplaire_disponible=1, resume="Un détective recherche des réplicants"),
    Film(id_media=4, titre='Taxi Driver', genre='Drame', nbr_exemplaire_disponible=3, resume="Un vétéran dérangé"),
]


MOCK_INVENTAIRE_MAGASIN = [
    (1, 101, 3), 
    (1, 102, 2),
    (3, 101, 1),
    (4, 102, 3),
    (2, 101, 0),
]

@router.get(
    "/",
    response_model=List[Film],
    summary="Consulter le répertoire et chercher des films par titre ou genre",
)
async def chercher_films(
    titre: Optional[str] = Query(None, description="Titre partiel ou complet du film."),
    genre: Optional[str] = Query(None, description="Genre du film pour filtrer la recherche."),
    disponible: Optional[bool] = Query(None, description="Filtrer pour n'afficher que les films disponibles (>0) ou non disponibles (=0)."), 
) -> List[Film]:
    resultats = MOCK_FILMS
    if titre:
        titre_lower = titre.lower()
        resultats = [film for film in resultats if titre_lower in film.titre.lower()]
    if genre:
        genre_lower = genre.lower()
        resultats = [film for film in resultats if genre_lower == film.genre.lower()]

    if disponible is True:
        resultats = [film for film in resultats if film.nbr_exemplaire_disponible > 0]
    elif disponible is False:
        resultats = [film for film in resultats if film.nbr_exemplaire_disponible == 0]

    return resultats

@router.get(
    "/details/{id_film}",
    response_model=Film,
    status_code=status.HTTP_200_OK,
    summary="Consulter les détails d'un film et sa disponibilité dans un magasin spécifique",
)
async def consulter_details_film(
    id_film: int = Path(..., description="ID du film à consulter."),
    id_magasin: Optional[int] = Query(None, description="ID du magasin pour vérifier la disponibilité.")
) -> Film:
    """
    CRITÈRE 5 & 6: Renvoie les détails du film et son statut de disponibilité dans un magasin spécifique (si id_magasin est fourni).
    CRITÈRE 7: Renvoie 404 si le film n'existe pas.
    """
    
    film = next((f for f in MOCK_FILMS if f.id_media == id_film), None)
    if not film:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail=f"Film avec ID {id_film} non trouvé."
        )

    film_response = film.model_copy()

    if id_magasin is not None:
        inventaire = next(
            (item for item in MOCK_INVENTAIRE_MAGASIN 
             if item[0] == id_film and item[1] == id_magasin), 
            None
        )
        

        est_disponible = inventaire[2] > 0 if inventaire else False
        film_response.est_disponible_dans_ce_magasin = est_disponible
    
    return film_response