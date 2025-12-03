from app.Interface.DTO.MagasinBaseDTO import MagasinBaseDTO
from pydantic import BaseModel

class MagasinReponse(MagasinBaseDTO):
    id: int
    nom: str
    adresse: str
    telephone: str
    status: bool
    nb_films_disponibles: int = 0

    # Optionnel : surcharge de l'égalité si besoin
    # def __eq__(self, other):
    #     if not isinstance(other, MagasinReponse):
    #         return NotImplemented
    #     return (
    #         self.id == other.id
    #         and self.nom == other.nom
    #         and self.adresse == other.adresse
    #         and self.telephone == other.telephone
    #         and self.status == other.status
    #         and self.nb_films_disponibles == other.nb_films_disponibles
    #     )
