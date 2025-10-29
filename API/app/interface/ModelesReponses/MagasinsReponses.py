from pydantic import BaseModel

class MagasinReponse(BaseModel):
    id: int
    nom: str
    adresse: str
    telephone: str
<<<<<<< HEAD:API/app/interface/ModelesReponses/MagasinsReponses.py
    statut: bool
=======
    statut: str
>>>>>>> dd40206 (Ajout du test ajouter un magasin):API/app/interface/ModèlesRéponses/MagasinsRéponses.py
