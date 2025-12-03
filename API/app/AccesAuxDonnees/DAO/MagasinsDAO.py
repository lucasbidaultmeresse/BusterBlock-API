from typing import List, Optional
import unicodedata
from app.Metier.Modele.Magasin import *
from app.AccesAuxDonnees.DAO.BaseDAO import BaseDAO
# import mariadb
from app.Metier.Modele.Film import Film

class MagasinsDAO(BaseDAO):

    def __init__(self, config):
        super().__init__(config)
        
    def convertir_enregistrement_en_magasin(self, enregistrements) -> List[Magasin]:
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
                    films=[]
                )
            if enregistrement["id"]:
                magasins_dict[magasin_id].films.append(Film(id=enregistrement["id"]))
        return list(magasins_dict.values())


    def obtenir_tous_les_magasins(self) -> List[Magasin]:
        conn = self.get_connexion()
        cur = conn.cursor(dictionary=True)

        try:
            cur.execute("""
                SELECT m.id, m.nom, m.adresse, m.telephone, m.status
                FROM magasins m
                LEFT JOIN films f ON f.id_magasin = m.id
                ORDER BY m.id
            """)
            enregistrements = cur.fetchall()
            return self.convertir_enregistrement_en_magasin(enregistrements)

        except Exception as e:
            print(f"Erreur lors de l'obtention des stations: {e}")
            return []
        
        finally:
            cur.close()
            conn.close()

    
    def obtenir_magasin_par_id(self, magasin_id: int) -> Optional[Magasin]:
        conn = self.get_connexion()
        cur = conn.cursor(dictionary=True)

        try:
            cur.execute("""
                SELECT id, nom, adresse, telephone, status
                FROM magasins
                WHERE id = %s
            """, (magasin_id,))

            enregistrements = cur.fetchall()
            magasins = self.convertir_enregistrement_en_magasin(enregistrements)
            return magasins[0] if magasins else None
        
        except Exception as e:
            print(f"Erreur lors de l'obtention du magasin {magasin_id}: {e}")
            return None
        
        finally:
            cur.close()
            conn.close()

    def obtenir_magasin_par_nom(self, nom: str) -> Optional[Magasin]:
        conn = self.get_connexion()
        cur = conn.cursor(dictionary=True)
        try:
            cur.execute("""
                SELECT m.id, m.nom, m.adresse, m.telephone, m.status, f.id
                FROM magasins m
                LEFT JOIN films f ON f.id_magasin = m.id
                WHERE LOWER(m.nom) = LOWER(%s)
            """, (nom,))
            enregistrements = cur.fetchall()
            magasins = self.convertir_enregistrement_en_magasin(enregistrements)
            return magasins[0] if magasins else None
        
        except Exception as e:
            print(f"Erreur lors de l'obtention du magasin {nom}: {e}")
            return None
        
        finally:
            cur.close()
            conn.close()

    def chercher_magasin_par_nom(self, nom: str) -> List[Magasin]:
        # Normaliser et nettoyer l'entrée
        nom = (nom or "").strip()
        nom = unicodedata.normalize("NFC", nom)

        # Si la chaîne est vide après nettoyage -> rien à chercher
        if not nom:
            return []

        # construire le pattern avec wildcards pour LIKE
        pattern = f"%{nom}%"

        conn = self.get_connexion()
        cur = conn.cursor(dictionary=True)
        try:
            cur.execute("""
                SELECT m.id, m.nom, m.adresse, m.telephone, m.status, f.id
                FROM magasins m
                LEFT JOIN films f ON f.id_magasin = m.id
                WHERE LOWER(m.nom) LIKE LOWER(%s)
            """, (pattern,))
            enregistrements = cur.fetchall()
            return self.convertir_enregistrement_en_magasin(enregistrements)    
        
        except Exception as e:
            print(f"Erreur lors de la recherche des magasins contenant {nom}: {e}")
            return []
        
        finally:
            cur.close()
            conn.close()

    def ajouter_magasin(self, magasin: Magasin) -> Optional[Magasin]:
        conn = self.get_connexion()
        cur = conn.cursor()

        try:
            cur.execute("""
                INSERT INTO magasins (id, nom, adresse, telephone, status)
                VALUES (%s, %s, %s, %s, %s)
            """, (magasin.id, magasin.nom, magasin.adresse, magasin.telephone, magasin.status))
            
            conn.commit()
            return self.obtenir_magasin_par_id(magasin.id)

        except Exception as e:
            conn.rollback()
            print(f"Erreur lors de la création d'un magasin: {e}")
            return None

        finally:
            cur.close()
            conn.close()


    def supprimer(self, magasin_id: int) -> bool:
        conn = self.get_connexion()
        cur = conn.cursor()

        try:
            cur.execute("DELETE FROM magasins WHERE id = %s", (magasin_id,))
            conn.commit()

            return cur.rowcount > 0

        except Exception as e:
            print(f"Erreur lors de la suppression du magasin {magasin_id}: {e}")
            conn.rollback()
            return False

        finally:
            cur.close()
            conn.close()

    def remplacer(self, magasin: Magasin) -> Optional[Magasin]:
        conn = self.get_connexion()
        cur = conn.cursor()

        try:
            cur.execute("""
                UPDATE magasins
                SET nom = %s, adresse = %s, telephone = %s, status = %s
                WHERE id = %s
            """, (magasin.nom, magasin.adresse, magasin.telephone, magasin.status, magasin.id))

            conn.commit()

            return self.obtenir_magasin_par_id(magasin.id)

        except Exception as e:
            conn.rollback()
            print(f"Erreur lors du remplacement du magasin {magasin.id} : {e}")
            return None

        finally:
            cur.close()
            conn.close()
