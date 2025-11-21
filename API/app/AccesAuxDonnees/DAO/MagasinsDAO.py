from typing import List
from app.Metier.Modele.Magasin import Magasin
from app.AccesAuxDonnees.DAO.BaseDAO import BaseDAO
import mariadb
#from app.Metier.Modele.Film import Film

class MagasinsDAO(BaseDAO):

    def __init__(self, config):
        super().__init__(config)

    def obtenir_tous_les_magasins(self) -> List[Magasin]:
        conn = self.get_connexion()
        cur = conn.cursor(dictionary=True)

        cur.execute("""
            SELECT m.id, m.nom, m.adresse, m.telephone, m.status
            FROM magasins m
            LEFT JOIN films f ON f.id_magasins = m.id
            ORDER BY m.id
        """)
        enregistrements = cur.fetchall()

        magasins_dict = {}
        for enregistrement in enregistrements:
            magasin_id = enregistrement["id"]
            if magasin_id not in magasins_dict:
                magasins_dict[magasin_id] = Magasin(
                    id=magasin_id,
                    nom=enregistrement["nom"],
                    adresse=enregistrement["adresse"],
                    telephone=enregistrement["telephone"],
                    status=enregistrement["status"],
                )
            # if enregistrement["code"]:
                # magasins_dict[magasin_id].films.append(film(code=enregistrement["code"]))

        cur.close()
        conn.close()

        return list(magasins_dict.values())

    def ajouter_magasin(self, magasin: Magasin) -> Magasin:
        conn = self.get_connexion()
        cur = conn.cursor()

        try:
            cur.execute("""
                INSERT INTO magasins (id, nom, adresse, telephone, status)
                VALUES (?, ?, ?, ?, ?)
            """, (magasin.id, magasin.nom, magasin.adresse, magasin.telephone, magasin.status))
            
            conn.commit()
            return magasin

        except mariadb.IntegrityError:
            raise ValueError("doublon")
        finally:
            cur.close()
            conn.close()

    def obtenir_par_id(self, magasin_id: int) -> Magasin:
        conn = self.get_connexion()
        cur = conn.cursor(dictionary=True)

        cur.execute("""
            SELECT id, nom, adresse, telephone, status
            FROM magasins
            WHERE id = ?
        """, (magasin_id,))

        row = cur.fetchone()
        cur.close()
        conn.close()

        if not row:
            raise ValueError("magasin inexistant")

        return Magasin(**row)

    def supprimer(self, magasin_id: int):
        conn = self.get_connexion()
        cur = conn.cursor()

        cur.execute("DELETE FROM magasins WHERE id = ?", (magasin_id,))
        conn.commit()

        cur.close()
        conn.close()

        if cur.rowcount == 0:
            raise ValueError("magasin inexistant")

    def remplacer(self, magasin_id: int, nouveau: Magasin) -> Magasin:
        conn = self.get_connexion()
        cur = conn.cursor()

        cur.execute("""
            UPDATE magasins
            SET nom = ?, adresse = ?, telephone = ?, status = ?
            WHERE id = ?
        """, (nouveau.nom, nouveau.adresse, nouveau.telephone, nouveau.status, magasin_id))

        conn.commit()

        if cur.rowcount == 0:
            cur.close()
            conn.close()
            raise ValueError("magasin inexistant")

        cur.close()
        conn.close()
        return nouveau
