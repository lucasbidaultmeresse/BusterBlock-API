from fastapi import APIRouter, HTTPException, Header

router = APIRouter()

#donnees utilisees
magasins = {1: {"nom": "Magasin 1", "actif": True},
            2: {"nom": "Magasin 2", "actif": True}}

@router.delete("/magasin/{magasin_id}")
async def supprimer_magasin(magasin_id: int, x_user_role: str | None = Header(None)):
    if x_user_role != "manager":
        raise HTTPException(status_code=403, detail="Non autorisé")

    if magasin_id not in magasins:
        raise HTTPException(status_code=404, detail="Magasin non trouvé")

    if magasin_id == 2:
        raise HTTPException(status_code=409, detail="Magasin lié à inventaire actif")

    del magasins[magasin_id]
    return {"message": "Magasin supprimé"}

