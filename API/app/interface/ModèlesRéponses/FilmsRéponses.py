from pydantic import BaseModel

class FilmRéponse(BaseModel):
    id: int
    id_magasin: int
    titre: str
    genre: str
    resumé: str
    nbr_exmplaires_disponible: int