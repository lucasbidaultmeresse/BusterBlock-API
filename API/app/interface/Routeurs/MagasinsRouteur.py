from fastapi import APIRouter, HTTPException, Header
from pydantic import BaseModel

router = APIRouter()

# donnees utilisees
magasins = {
    1: {"nom": "Magasin 1", "adresse": "123 rue A", "telephone": "5141111111", "statut": "ouvert"},
    2: {"nom": "Magasin 2", "adresse": "456 rue B", "telephone": "5142222222", "statut": "fermé"}
}

class MagasinModification(BaseModel):
    nom: str
    adresse: str
    telephone: str
    statut: str

@router.put("/magasin/{magasin_id}")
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

