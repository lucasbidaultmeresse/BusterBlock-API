from pydantic import BaseModel

class MagasinRéponse(BaseModel):
    id: int
    nom: str
    adresse: str
    teléphone: str
    statut: bool