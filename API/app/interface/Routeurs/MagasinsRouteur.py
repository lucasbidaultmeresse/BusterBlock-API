from fastapi import APIRouter, Query, HTTPException
#from typing import List
from pydantic import BaseModel
from pydantic import BaseModel
from fastapi import APIRouter, HTTPException, status, Response
from app.Interface.ModelesReponses.MagasinsReponses import MagasinReponse
from fastapi.responses import JSONResponse
from typing import List, Union
from fastapi import Query

routeur = APIRouter(prefix="/magasins", tags=["Magasins"])

# --------------------------
# MODELE
# --------------------------
class Magasin(BaseModel):
    id: int
    nom: str
    adresse: str
    telephone: str
    status: bool

# --------------------------
# DONNÉES DE TEST (DEMO)
# --------------------------
magasins = [
    MagasinReponse(
        id=1, 
        nom="BusterBlock Montréal", 
        adresse="145 Rue Sainte-Catherine, Montréal, QC", 
        telephone="514-890-1234", 
        status=True
    ),
    MagasinReponse(id=2, nom="BusterBlock Laval", adresse="2100 Boulevard Le Corbusier, Laval, QC", telephone="450-322-8877", status=False),
    MagasinReponse(id=3, nom="BusterBlock Québec", adresse="84 Rue Saint-Jean, Québec, QC", telephone="418-652-0911", status=True),
    MagasinReponse(id=4, nom="BusterBlock Gatineau", adresse="200 Boulevard Gréber, Gatineau, QC", telephone="819-777-4321", status=True),
    MagasinReponse(id=5, nom="BusterBlock Sherbrooke", adresse="91 Rue King Ouest, Sherbrooke, QC", telephone="819-563-2233", status=False),
    MagasinReponse(id=6, nom="BusterBlock Trois-Rivières", adresse="50 Rue des Forges, Trois-Rivières, QC", telephone="819-370-9955", status=True),
    MagasinReponse(id=7, nom="BusterBlock Longueuil", adresse="123 Rue Saint-Charles Ouest, Longueuil, QC", telephone="450-677-0910", status=True),
    MagasinReponse(id=8, nom="BusterBlock Repentigny", adresse="79 Boulevard Brien, Repentigny, QC", telephone="450-581-1222", status=True),
    MagasinReponse(id=9, nom="BusterBlock Drummondville", adresse="15 Rue Lindsay, Drummondville, QC", telephone="819-478-3344", status=True),
    MagasinReponse(id=10, nom="BusterBlock Lévis", adresse="44 Route du Président-Kennedy, Lévis, QC", telephone="418-835-5566", status=False)
]

# ---------------------------------------------------------
#       🔍 ROUTE UNIQUE POUR TOUTES LES RECHERCHES
# ---------------------------------------------------------
@routeur.get("", response_model=dict)
def obtenir_ou_rechercher_magasins(
    nom: str = Query(None),
    adresse: str = Query(None)
):
    if nom:
        resultats = [m for m in magasins if m.nom.lower() == nom.lower()]
        if resultats:
            return {"resultat": resultats, "message": ""}
        else:
            return {"resultat": [], "message": "Aucun magasin ne correspond à la recherche"}

    if adresse:
        resultats = [m for m in magasins if adresse.lower() in m.adresse.lower()]
        if resultats:
            return {"resultat": resultats, "message": ""}
        else:
            return {"resultat": [], "message": "Aucun magasin ne correspond à la recherche"}

    # Liste complète
    if magasins:
        return {"resultat": magasins, "message": ""}
    else:
        return {"resultat": [], "message": "Aucun magasin n'existe"}

# ---------------------------------------------------------
#       🔍 NOUVELLE ROUTE : recherche par ID
# ---------------------------------------------------------
@routeur.get("/{magasin_id}", response_model=dict)
def obtenir_magasin_par_id(magasin_id: int):
    for m in magasins:
        if m.id == magasin_id:
            return {"resultat": [m], "message": ""}
    return {"resultat": [], "message": "Aucun magasin ne correspond à la recherche"}


#------------------------------------------------------------------------------------------------------------
# # ---------------------------------------------------------
# #             NE PAS TOUCHER → POST EXISTANT
# # ---------------------------------------------------------
# @routeur.post("", response_model=dict)
# def ajouter_magasin(magasin: Magasin):
#     magasins.append(magasin)
#     return {"resultat": [magasin], "message": "Magasin ajouté avec succès"}

# # ---------------------------------------------------------
# #             NE PAS TOUCHER → PUT EXISTANT
# # ---------------------------------------------------------
# @routeur.put("/{magasin_id}", response_model=dict)
# def modifier_magasin(magasin_id: int, magasin_maj: Magasin):
#     for i, m in enumerate(magasins):
#         if m.id == magasin_id:
#             magasins[i] = magasin_maj
#             return {"resultat": [magasin_maj], "message": "Magasin modifié avec succès"}
#     return {"resultat": [], "message": "Magasin non trouvé"}

from fastapi import Depends

# --------------------------
# Dépendances et utilitaires
# --------------------------
class User(BaseModel):
    id: int
    username: str
    is_manager: bool

# Dépendance pour récupérer l'utilisateur courant
def get_current_user():
    # Pour test : renvoie un manager par défaut
    return User(id=1, username="manager1", is_manager=True)

# Inventaires actifs simulés
inventaires_actifs = [
    {"magasin_id": 1, "produits": [100, 101]},
    {"magasin_id": 3, "produits": [105]},
]

def magasin_has_active_inventory(magasin_id: int) -> bool:
    return any(inv["magasin_id"] == magasin_id for inv in inventaires_actifs)

# --------------------------
# ROUTES AJOUTER / MODIFIER / SUPPRIMER
# --------------------------

# Ajouter un magasin
@routeur.post("", response_model=dict, status_code=201)
def ajouter_magasin(magasin: Magasin, current_user: User = Depends(get_current_user)):
    if not current_user.is_manager:
        raise HTTPException(status_code=403, detail="Utilisateur non autorisé")
    # Validation simple : toutes les informations doivent être présentes
    if not magasin.nom or not magasin.adresse or not magasin.telephone:
        raise HTTPException(status_code=422, detail="Informations du magasin invalides")
    magasins.append(magasin)
    return {"resultat": [magasin], "message": "Magasin ajouté avec succès"}

# Modifier un magasin
@routeur.put("/{magasin_id}", response_model=dict)
def modifier_magasin(magasin_id: int, magasin_maj: Magasin, current_user: User = Depends(get_current_user)):
    if not current_user.is_manager:
        raise HTTPException(status_code=403, detail="Utilisateur non autorisé")
    for i, m in enumerate(magasins):
        if m.id == magasin_id:
            if not magasin_maj.nom or not magasin_maj.adresse or not magasin_maj.telephone:
                raise HTTPException(status_code=400, detail="Informations invalides")
            magasins[i] = magasin_maj
            return {"resultat": [magasin_maj], "message": "Magasin modifié avec succès"}
    raise HTTPException(status_code=404, detail="Magasin non trouvé")

# Supprimer un magasin
@routeur.delete("/{magasin_id}", response_model=dict)
def supprimer_magasin(magasin_id: int, current_user: User = Depends(get_current_user)):
    if not current_user.is_manager:
        raise HTTPException(status_code=403, detail="Utilisateur non autorisé")
    for i, m in enumerate(magasins):
        if m.id == magasin_id:
            if magasin_has_active_inventory(magasin_id):
                raise HTTPException(status_code=409, detail="Magasin lié à un inventaire actif")
            del magasins[i]
            return {"resultat": [], "message": "Magasin supprimé avec succès"}
    raise HTTPException(status_code=404, detail="Magasin non trouvé")
