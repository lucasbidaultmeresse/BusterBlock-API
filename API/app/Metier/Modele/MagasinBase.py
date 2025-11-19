from pydantic import BaseModel

class MagasinBase(BaseModel):
    id: int
    nom: str
    adresse: str
    telephone: str
    status: bool

    def __eq__(self, other):
        if not isinstance(other, MagasinBase):
            return NotImplemented

        return (
            self.id == other.id
            and self.nom == other.nom
            and self.adresse == other.adresse
            and self.telephone == other.telephone
            and self.status == other.status
        )
