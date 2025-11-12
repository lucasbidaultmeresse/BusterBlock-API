from pydantic import BaseModel

class MagasinReponse(BaseModel):
    id: int
    nom: str
    adresse: str
    telephone: str
    status: bool