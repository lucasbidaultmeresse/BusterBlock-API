# from fastapi import APIRouter, Query, HTTPException
# from pydantic import BaseModel
# from pydantic import BaseModel
# from fastapi import APIRouter, HTTPException, status, Response
# from app.Interface.ModelesReponses.MagasinsReponses import MagasinReponse
# from fastapi.responses import JSONResponse
# from typing import List, Union
# from fastapi import Depends
# from app.Metier.Services.MagasinsService import MagasinsService
# from app.AccesAuxDonnees.DAO.MagasinsDAO import MagasinsDAO
# from app.Metier.Modele.Magasin import Magasin

# routeur = APIRouter(prefix="/magasins", tags=["Magasins"])

# # class Magasin(BaseModel):
# #     id: int
# #     nom: str
# #     adresse: str
# #     telephone: str
# #     status: bool

# magasins = [
#     MagasinReponse(
#         id=1, 
#         nom="BusterBlock Montréal", 
#         adresse="145 Rue Sainte-Catherine, Montréal, QC", 
#         telephone="514-890-1234", 
#         status=True
#     ),
#     MagasinReponse(
#         id=2, 
#         nom="BusterBlock Laval", 
#         adresse="2100 Boulevard Le Corbusier, Laval, QC", 
#         telephone="450-322-8877", 
#         status=False
#     ),
#     MagasinReponse(
#         id=3, 
#         nom="BusterBlock Québec", 
#         adresse="84 Rue Saint-Jean, Québec, QC", 
#         telephone="418-652-0911", 
#         status=True
#     ),
#     MagasinReponse(
#         id=4, 
#         nom="BusterBlock Gatineau", 
#         adresse="200 Boulevard Gréber, Gatineau, QC", 
#         telephone="819-777-4321", 
#         status=True
#     ),
#     MagasinReponse(
#         id=5, 
#         nom="BusterBlock Sherbrooke", 
#         adresse="91 Rue King Ouest, Sherbrooke, QC", 
#         telephone="819-563-2233", 
#         status=False
#     ),
#     MagasinReponse(
#         id=6, 
#         nom="BusterBlock Trois-Rivières", 
#         adresse="50 Rue des Forges, Trois-Rivières, QC", 
#         telephone="819-370-9955", 
#         status=True
#     ),
#     MagasinReponse(
#         id=7, 
#         nom="BusterBlock Longueuil", 
#         adresse="123 Rue Saint-Charles Ouest, Longueuil, QC", 
#         telephone="450-677-0910", 
#         status=True
#     ),
#     MagasinReponse(
#         id=8, 
#         nom="BusterBlock Repentigny", 
#         adresse="79 Boulevard Brien, Repentigny, QC", 
#         telephone="450-581-1222", 
#         status=True),
#     MagasinReponse(
#         id=9, 
#         nom="BusterBlock Drummondville", 
#         adresse="15 Rue Lindsay, Drummondville, QC", 
#         telephone="819-478-3344", 
#         status=True
#     ),
#     MagasinReponse(
#         id=10, 
#         nom="BusterBlock Lévis", 
#         adresse="44 Route du Président-Kennedy, Lévis, QC", 
#         telephone="418-835-5566",
#         status=False
#     )
# ]
# """
# # Route avec racine unique pour les recherches par nom, adresse
# @routeur.get("", response_model=dict)
# def obtenir_ou_rechercher_magasins(
#     nom: str = Query(None),
#     adresse: str = Query(None)
# ):
#     if nom:
#         resultats = [m for m in magasins if m.nom.lower() == nom.lower()]
#         if resultats:
#             return {"resultat": resultats, "message": ""}
#         else:
#             return {"resultat": [], "message": "Aucun magasin ne correspond à la recherche"}

#     if adresse:
#         resultats = [m for m in magasins if adresse.lower() in m.adresse.lower()]
#         if resultats:
#             return {"resultat": resultats, "message": ""}
#         else:
#             return {"resultat": [], "message": "Aucun magasin ne correspond à la recherche"}

#     # Liste complète
#     if magasins:
#         return {"resultat": magasins, "message": ""}
#     else:
#         return {"resultat": [], "message": "Aucun magasin n'existe"}

# #  recherche par ID
# @routeur.get("/{magasin_id}", response_model=dict)
# def obtenir_magasin_par_id(magasin_id: int):
#     for m in magasins:
#         if m.id == magasin_id:
#             return {"resultat": [m], "message": ""}
#     return {"resultat": [], "message": "Aucun magasin ne correspond à la recherche"}

# #----------------------------------------------------------------------------------------------------------------
# # Dépendances et utilitaires
# class User(BaseModel):
#     id: int
#     username: str
#     is_manager: bool

# # Dépendance pour récupérer l'utilisateur courant
# def get_current_user():
#     # Pour test : renvoie un manager par défaut
#     return User(id=1, username="manager1", is_manager=True)

# # Inventaires actifs simulés
# inventaires_actifs = [
#     {"magasin_id": 1, "produits": [100, 101]},
#     {"magasin_id": 3, "produits": [105]},
# ]

# def magasin_has_active_inventory(magasin_id: int) -> bool:
#     return any(inv["magasin_id"] == magasin_id for inv in inventaires_actifs)

# # Routes pour le CRUD
# # Ajouter un magasin
# @routeur.post("", response_model=dict, status_code=201)
# def ajouter_magasin(magasin: Magasin, current_user: User = Depends(get_current_user)):
#     if not current_user.is_manager:
#         raise HTTPException(status_code=403, detail="Utilisateur non autorisé")
#     # Validation simple : toutes les informations doivent être présentes
#     if not magasin.nom or not magasin.adresse or not magasin.telephone:
#         raise HTTPException(status_code=422, detail="Informations du magasin invalides")
#     magasins.append(magasin)
#     return {"resultat": [magasin], "message": "Magasin ajouté avec succès"}

# # Modifier un magasin
# @routeur.put("/{magasin_id}", response_model=dict)
# def modifier_magasin(magasin_id: int, magasin_maj: Magasin, current_user: User = Depends(get_current_user)):
#     if not current_user.is_manager:
#         raise HTTPException(status_code=403, detail="Utilisateur non autorisé")
#     for i, m in enumerate(magasins):
#         if m.id == magasin_id:
#             if not magasin_maj.nom or not magasin_maj.adresse or not magasin_maj.telephone:
#                 raise HTTPException(status_code=400, detail="Informations invalides")
#             magasins[i] = magasin_maj
#             return {"resultat": [magasin_maj], "message": "Magasin modifié avec succès"}
#     raise HTTPException(status_code=404, detail="Magasin non trouvé")

# # Supprimer un magasin
# @routeur.delete("/{magasin_id}", response_model=dict)
# def supprimer_magasin(magasin_id: int, current_user: User = Depends(get_current_user)):
#     if not current_user.is_manager:
#         raise HTTPException(status_code=403, detail="Utilisateur non autorisé")
#     for i, m in enumerate(magasins):
#         if m.id == magasin_id:
#             if magasin_has_active_inventory(magasin_id):
#                 raise HTTPException(status_code=409, detail="Magasin lié à un inventaire actif")
#             del magasins[i]
#             return {"resultat": [], "message": "Magasin supprimé avec succès"}
#     raise HTTPException(status_code=404, detail="Magasin non trouvé")
# """
# #-------------------------------------------------------------------------------------------------

# class MagasinsRouteur:
#     def __init__(self, service: MagasinsService = Depends()):
#         self.service = service
#         self.routeur = APIRouter(prefix="/magasins", tags=["magasins"])
#         self._configurer_routes()

#     def _configurer_routes(self):

#         @self.routeur.get("/", response_model=list[MagasinReponse])
#         def obtenir_magasins():
#             return self.service.lister_magasins()

#         @self.routeur.get("/{magasin_id}", response_model=MagasinReponse)
#         def obtenirMagasinParID(magasin_id: int,
#                                 service: MagasinsService = Depends(lambda: self.service)):
#             # for magasin in magasins:
#             #     if magasin.id == magasin_id:
#             #         return magasin
#             # raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Magasin inexistant")
#             return self.service.obtenir_par_id(magasin_id)

#         @self.routeur.post("/", response_model=MagasinReponse, status_code=status.HTTP_201_CREATED)
#         # def creer_magasin(magasin: MagasinReponse):
#         #     # Vérifier si l'id ou le nom existent déjà
#         #     if any(m.id == magasin.id for m in magasins):
#         #         raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Un magasin avec cet identifiant existe déjà.")
#         #     if any(m.nom.lower() == magasin.nom.lower() for m in magasins):
#         #         raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Un magasin avec ce nom existe déjà.")

#         #     magasins.append(magasin)
#         #     return magasin
#         def creer_magasin(magasin: Magasin):
#             return self.service.ajouter(magasin)

#         @self.routeur.put("/{magasin_id}", response_model=MagasinReponse)
#         # def remplacer_magasin(magasin_id: int, nouveau_magasin: MagasinReponse):
#         #     if any(m.nom.lower() == nouveau_magasin.nom.lower() for m in magasins):
#         #         raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Un magasin avec ce nom existe déjà.")

#         #     nouveau_magasin.id = magasin_id

#         #     for index, magasin in enumerate(magasins):
#         #         if magasin.id == magasin_id:
#         #             magasins[index] = nouveau_magasin
#         #             return JSONResponse(content=nouveau_magasin.model_dump(), status_code=status.HTTP_200_OK)
            
#         #     magasins.append(magasin) 

#         #     return JSONResponse(content=nouveau_magasin.model_dump(), status_code=status.HTTP_201_CREATED)
#         def remplacer_magasin(magasin_id: int, magasin: Magasin):
#             return self.service.remplacer(magasin_id, magasin)

#         @self.routeur.delete("/{magasin_id}", status_code=status.HTTP_204_NO_CONTENT)
#         def retirerMagasinParID(magasin_id: int):
#             # for index, magasin in enumerate(magasins):
#             #     if magasin.id == magasin_id:
#             #         magasins.pop(index)
#             #         return
#             # raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Magasin inexistant")
#             self.service.retirer(magasin_id)
#             return

##################################

from fastapi import APIRouter, status, Response, Query, Depends
from typing import List, Optional
from app.Metier.Services.MagasinsService import MagasinsService
from app.Interface.DTO.MagasinCreation import MagasinCreation
from app.Interface.DTO.MagasinModification import MagasinModification
from app.Interface.DTO.MagasinRemplacement import MagasinRemplacement
from app.Interface.DTO.MagasinsReponse import MagasinReponse
from app.Interface.Securite.auth0 import require_role


class MagasinsRouteur:
    def __init__(self, service: MagasinsService):
        self.service = service
        self.routeur = APIRouter(prefix="/magasins", tags=["magasins"])
        self._configurer_routes()

    def _configurer_routes(self):

        @self.routeur.get("/{magasin_id}", response_model=MagasinReponse)
        def obtenir_magasin_par_id(magasin_id: int, user: dict = Depends(require_role("visiteur", "membre", "employe", "manager"))) -> MagasinReponse:
            return self.service.obtenir_magasin_par_id(magasin_id)

        @self.routeur.get("", response_model=List[MagasinReponse])
        def obtenir_magasins(nom: Optional[str] = Query(None, description="Nom complet ou partiel du magasin"), user: dict = Depends(require_role("visiteur", "membre", "employe", "manager"))) -> List[MagasinReponse]:
            if nom:
                return self.service.chercher_magasin_par_nom(nom)
            return self.service.obtenir_tous_les_magasins()

        @self.routeur.post("", response_model=MagasinReponse, status_code=status.HTTP_201_CREATED)
        def creer_magasin(magasin: MagasinCreation, user: dict = Depends(require_role("manager"))) -> MagasinReponse:
            return self.service.créer_magasin(magasin)

        @self.routeur.put("/{magasin_id}", response_model=MagasinReponse)
        def remplacer_magasin(magasin_id: int, magasin: MagasinRemplacement, réponse: Response, user: dict = Depends(require_role("manager"))) -> MagasinReponse:
            magasin_réponse, créé = self.service.remplacer_magasin(magasin_id, magasin)
            réponse.status_code = status.HTTP_201_CREATED if créé else status.HTTP_200_OK
            return magasin_réponse

        @self.routeur.patch("/{magasin_id}", response_model=MagasinReponse)
        def modifier_magasin(magasin_id: int, modifs: MagasinModification, user: dict = Depends(require_role("manager", "employe"))) -> MagasinReponse:
            return self.service.modifier_magasin(magasin_id, modifs)

        @self.routeur.delete("/{magasin_id}", status_code=status.HTTP_204_NO_CONTENT)
        def supprimer_magasin(magasin_id: int, user: dict = Depends(require_role("manager"))) -> None:
            self.service.supprimer_magasin(magasin_id)
            
###########################################################
