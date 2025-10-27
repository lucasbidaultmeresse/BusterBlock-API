from fastapi import APIRouter, HTTPException, status, Response
from app.Interface.ModelesReponses.MagasinsReponses import MagasinReponse
from fastapi.responses import JSONResponse

routeur = APIRouter(prefix="/magasins", tags=["magasins"])

magasins = [
    MagasinReponse(
        id=1,
        nom="VidéoMax Montréal",
        adresse="145 Rue Sainte-Catherine, Montréal, QC",
        telephone="514-890-1234",
        statut=True
    ),
    MagasinReponse(
        id=2,
        nom="Cinéma-Club Laval",
        adresse="2100 Boulevard Le Corbusier, Laval, QC",
        telephone="450-322-8877",
        statut=False
    ),
    MagasinReponse(
        id=3,
        nom="SuperVidéo Québec",
        adresse="84 Rue Saint-Jean, Québec, QC",
        telephone="418-652-0911",
        statut=True
    ),
    MagasinReponse(
        id=4,
        nom="FilmZone Gatineau",
        adresse="200 Boulevard Gréber, Gatineau, QC",
        telephone="819-777-4321",
        statut=True
    ),
    MagasinReponse(
        id=5,
        nom="MegaMovie Sherbrooke",
        adresse="91 Rue King Ouest, Sherbrooke, QC",
        telephone="819-563-2233",
        statut=False
    ),
    MagasinReponse(
        id=6,
        nom="VideoÉlite Trois-Rivières",
        adresse="50 Rue des Forges, Trois-Rivières, QC",
        telephone="819-370-9955",
        statut=True
    ),
    MagasinReponse(
        id=7,
        nom="LocaFilm Longueuil",
        adresse="123 Rue Saint-Charles Ouest, Longueuil, QC",
        telephone="450-677-0910",
        statut=True
    ),
    MagasinReponse(
        id=8,
        nom="CinéMag Repentigny",
        adresse="79 Boulevard Brien, Repentigny, QC",
        telephone="450-581-1222",
        statut=True
    ),
    MagasinReponse(
        id=9,
        nom="MovieHouse Drummondville",
        adresse="15 Rue Lindsay, Drummondville, QC",
        telephone="819-478-3344",
        statut=True
    ),
    MagasinReponse(
        id=10,
        nom="Cinérama Lévis",
        adresse="44 Route du Président-Kennedy, Lévis, QC",
        telephone="418-835-5566",
        statut=False
    )
]

@routeur.get("/{magasin_id}", response_model=MagasinReponse)
def obtenirMagasinParID(magasin_id: int):
    for magasin in magasins:
        if magasin.id == magasin_id:
            return magasin
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Magasin inexistant ou introuvable")
