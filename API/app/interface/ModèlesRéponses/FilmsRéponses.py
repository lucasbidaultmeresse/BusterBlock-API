from pydantic import BaseModel

class FilmRéponse(BaseModel):
    id: int
    id_magasin: int
    titre: str
    genre: str
    résumé: str
    nbr_exemplaires_disponible: int