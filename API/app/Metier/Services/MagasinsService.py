from typing import List
from app.Metier.Modele.Magasin import Magasin
from app.AccesAuxDonnees.DAO.MagasinsDAO import MagasinsDAO
from app.Interface.ModelesReponses.MagasinsReponses import MagasinReponse
from fastapi import HTTPException, status

class MagasinsService:
    def __init__(self, dao: MagasinsDAO):
        self.dao = dao

    def convertir_magasin_en_reponse(self, magasin: Magasin) -> MagasinReponse:
        return MagasinReponse(
            id=magasin.id,
            nom=magasin.nom,
            adresse=magasin.adresse,
            telephone=magasin.telephone,
            status=magasin.status,
            #total_inventaire=len(magasin.films)
            nb_films_disponibles=len(magasin.films)
        )

    def lister_magasins(self) -> List[MagasinReponse]:
        magasins = self.dao.obtenir_tous_les_magasins()
        return [self.convertir_magasin_en_reponse(m) for m in magasins]

    def obtenir_par_id(self, magasin_id: int) -> MagasinReponse:
        try:
            magasin = self.dao.obtenir_par_id(magasin_id)
            return self.convertir_magasin_en_reponse(magasin)
        except ValueError as e:
            raise HTTPException(status_code=404, detail=str(e))

    def ajouter(self, magasin: Magasin) -> MagasinReponse:
        try:
            nouveau = self.dao.ajouter_magasin(magasin)
            return self.convertir_magasin_en_reponse(nouveau)
        except ValueError as e:
            raise HTTPException(status_code=409, detail=str(e))

    def remplacer(self, magasin_id: int, nouveau: Magasin) -> MagasinReponse:
        try:
            nouveau.id = magasin_id
            resultat = self.dao.remplacer(magasin_id, nouveau)
            return self.convertir_magasin_en_reponse(resultat)
        except ValueError as e:
            raise HTTPException(status_code=404, detail=str(e))

    def retirer(self, magasin_id: int):
        try:
            self.dao.supprimer(magasin_id)
        except ValueError as e:
            raise HTTPException(status_code=404, detail=str(e))