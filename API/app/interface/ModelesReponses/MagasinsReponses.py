from pydantic import BaseModel

class MagasinReponse(BaseModel):
    id: int
    nom: str
    adresse: str
    telephone: str
    status: bool
    
from app.Metier.Modele.MagasinBase import MagasinBase

class MagasinReponse(MagasinBase):
    nb_films_disponibles: int = 0

    def __eq__(self, other):
        if not isinstance(other, MagasinReponse):
            return NotImplemented
        return super().__eq__(other) and self.nb_films_disponibles == other.nb_films_disponibles
