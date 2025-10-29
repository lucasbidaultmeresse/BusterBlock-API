from fastapi import APIRouter, HTTPException
<<<<<<< HEAD
from app.Interface.ModelesReponses.MagasinsReponses import MagasinReponse
=======
from fastapi import APIRouter, HTTPException, Header
from app.Interface.ModèlesRéponses.MagasinsRéponses import MagasinRéponse

router = APIRouter()


@router.post("/magasin/ajouter_un_Magasin", response_model=MagasinRéponse,status_code=201)
async def ajouter_magasin(
    magasin: MagasinRéponse,
    x_user_role: str | None = Header(None)
):

    if x_user_role != "manager":
        raise HTTPException(status_code=403, detail="Opération interdite")

    if not magasin.nom or not magasin.adresse or not magasin.telephone or not magasin.statut:
        raise HTTPException(status_code=400, detail="Champs invalides")

    return magasin
>>>>>>> dd40206 (Ajout du test ajouter un magasin)
