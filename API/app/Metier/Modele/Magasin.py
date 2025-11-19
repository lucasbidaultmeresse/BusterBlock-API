from typing import List
from app.Metier.Modele.MagasinBase import MagasinBase
from app.Metier.Modele.Film import Film
from pydantic import Field

class Magasin(MagasinBase):
    films: List[Film] = Field(default_factory=list)

    def __eq__(self, other):
        if not isinstance(other, Magasin):
            return NotImplemented

        return super().__eq__(other) and self.films == other.films
