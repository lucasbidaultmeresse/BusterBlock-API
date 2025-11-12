from pydantic import BaseModel
from fastapi import APIRouter, HTTPException, status, Response, Header
from app.Interface.ModelesReponses.MagasinsReponses import MagasinReponse
from fastapi.responses import JSONResponse
from typing import List, Union
from fastapi import Query

routeur = APIRouter(prefix="/magasins", tags=["magasins"])

magasins = [
    MagasinReponse(
        id=1,
        nom="BusterBlock Montréal",
        adresse="145 Rue Sainte-Catherine, Montréal, QC",
        telephone="514-890-1234",
        status=True
    ),
    MagasinReponse(
        id=2,
        nom="BusterBlock Laval",
        adresse="2100 Boulevard Le Corbusier, Laval, QC",
        telephone="450-322-8877",
        status=False
    ),
    MagasinReponse(
        id=3,
        nom="BusterBlock Québec",
        adresse="84 Rue Saint-Jean, Québec, QC",
        telephone="418-652-0911",
        status=True
    ),
    MagasinReponse(
        id=4,
        nom="BusterBlock Gatineau",
        adresse="200 Boulevard Gréber, Gatineau, QC",
        telephone="819-777-4321",
        status=True
    ),
    MagasinReponse(
        id=5,
        nom="BusterBlock Sherbrooke",
        adresse="91 Rue King Ouest, Sherbrooke, QC",
        telephone="819-563-2233",
        status=False
    ),
    MagasinReponse(
        id=6,
        nom="BusterBlock Trois-Rivières",
        adresse="50 Rue des Forges, Trois-Rivières, QC",
        telephone="819-370-9955",
        status=True
    ),
    MagasinReponse(
        id=7,
        nom="BusterBlock Longueuil",
        adresse="123 Rue Saint-Charles Ouest, Longueuil, QC",
        telephone="450-677-0910",
        status=True
    ),
    MagasinReponse(
        id=8,
        nom="BusterBlock Repentigny",
        adresse="79 Boulevard Brien, Repentigny, QC",
        telephone="450-581-1222",
        status=True
    ),
    MagasinReponse(
        id=9,
        nom="BusterBlock Drummondville",
        adresse="15 Rue Lindsay, Drummondville, QC",
        telephone="819-478-3344",
        status=True
    ),
    MagasinReponse(
        id=10,
        nom="BusterBlock Lévis",
        adresse="44 Route du Président-Kennedy, Lévis, QC",
        telephone="418-835-5566",
        status=False
    )
]


# Obtenir la liste complète des magasins ou s'il n'ya aucun magasin
@routeur.get("", response_model=Union[List[MagasinReponse], dict])
def obtenir_liste_magasins():
    # Retourne tous les magasins existants avec leurs détails.
    # Si aucun magasin n'existe, retourne une liste vide et un message.
    if not magasins:
        return {"message": "Aucun magasin n'est disponible actuellement", "magasins": []}

    return magasins


# Obtenir la liste publique (non-authentifié)
@routeur.get("/public", response_model=Union[List[MagasinReponse], dict])
def obtenir_liste_magasins_publique(est_publique: bool = True):
    # Route publique : accessible à un utilisateur non authentifié
    # - Si la liste est publique (est_publique=True), retourne les magasins.
    # - Sinon, renvoie une erreur 401 Unauthorized.
    if not est_publique:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Accès non autorisé à la liste des magasins"
        )

    if not magasins:
        return {"message": "Aucun magasin n'est disponible actuellement", "magasins": []}

    return magasins

# Recherche par ID
@routeur.get("/{magasin_id}", response_model=MagasinReponse)
def obtenirMagasinParID(magasin_id: int):
    for magasin in magasins:
        if magasin.id == magasin_id:
            return magasin
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Magasin inexistant ou introuvable")

# Recherche par nom, adresse ou critère général ---
@routeur.get("/", response_model=Union[MagasinReponse, List[MagasinReponse], dict])
def rechercherMagasins(
    nom: str = Query(None, description="Nom exact du magasin"),
    adresse: str = Query(None, description="Texte partiel dans l'adresse"),
    q: str = Query(None, description="Nom ou adresse contenant le critère général")
):
    # Recherche par nom exact retourne un dictionnaire si trouvé
    if nom:
        for magasin in magasins:
            if magasin.nom.lower() == nom.lower():
                return magasin
        return {"resultat": [], "message": "Aucun magasin ne correspond à la recherche"}

    # Recherche par adresse partielle
    if adresse:
        resultats = [magasin for magasin in magasins if adresse.lower() in magasin.adresse.lower()]
        if resultats:
            return resultats
        return {"resultat": [], "message": "Aucun magasin ne correspond à la recherche"}

    # Recherche par critère général
    if q:
        resultats = [magasin for magasin in magasins if q.lower() in magasin.nom.lower() or q.lower() in magasin.adresse.lower()]
        if resultats:
            return resultats
        return {"resultat": [], "message": "Aucun magasin ne correspond à la recherche"}

    # Aucun paramètre retourne tous les magasins
    return magasins


# Modification
class MagasinModification(BaseModel):
    nom: str
    adresse: str
    telephone: str
    statut: str

@routeur.put("/magasin/{magasin_id}")
async def modifier_magasin(
    magasin_id: int,
    modifications: MagasinModification,
    x_user_role: str | None = Header(None)
):
    if x_user_role != "manager":
        raise HTTPException(status_code=403, detail="Non autorisé")

    if magasin_id not in magasins:
        raise HTTPException(status_code=404, detail="Magasin non trouvé")

    if not modifications.nom or not modifications.adresse:
        raise HTTPException(status_code=400, detail="Informations invalides")

    magasins[magasin_id] = modifications.dict()
    return {"message": "Magasin modifié", "magasin": magasins[magasin_id]}

    del magasins[magasin_id]
    return {"message": "Magasin supprimé"}



@routeur.post("/magasin/ajouter_un_Magasin", response_model=MagasinReponse,status_code=201)
async def ajouter_magasin(
    magasin: MagasinReponse,
    x_user_role: str | None = Header(None)
):

    if x_user_role != "manager":
        raise HTTPException(status_code=403, detail="Opération interdite")

    if not magasin.nom or not magasin.adresse or not magasin.telephone or not magasin.statut:
        raise HTTPException(status_code=400, detail="Champs invalides")

    return magasin
