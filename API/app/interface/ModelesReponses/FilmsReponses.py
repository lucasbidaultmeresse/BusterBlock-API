from pydantic import BaseModel

class FilmReponse(BaseModel):
    id: int
    id_magasin: int
    titre: str
    genre: str
    resumé: str
    disponibilite: bool