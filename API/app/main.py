from fastapi import FastAPI, Depends
from app.Interface.Routeurs import MagasinsRouteur #, FilmsRouteur
import os
from pathlib import Path
from dotenv import load_dotenv
from app.Interface.Routeurs.MagasinsRouteur import MagasinsRouteur
from app.AccesAuxDonnees.DAO.MagasinsDAO import MagasinsDAO
from app.Metier.Services.MagasinsService import MagasinsService
from fastapi.middleware.cors import CORSMiddleware
from app.Interface.Securite.auth0 import exiger_jeton #, exiger_role
# from app.Interface.Securite.auth0 import exiger_jeton, exiger_role



# chemin_dotenv = Path(__file__).resolve().parent.parent / ".env"
# load_dotenv(chemin_dotenv)

# config_bd = {
#     "host": os.getenv("MARIADB_HOST"),
#     "user": os.getenv("MARIADB_USER"),
#     "password": os.getenv("MARIADB_PASSWORD"),
#     "database": os.getenv("MARIADB_DATABASE"),
#     "port": int(os.getenv("MARIADB_PORT", 3306))
# }

# dao = MagasinsDAO(config_bd)
# service = MagasinsService(dao)
# magasin_routeur = MagasinsRouteur(service)

# app = FastAPI()


# @app.get("/")
# def root():
#     return {"Magasins" : service.lister_magasins()}

# app.include_router(magasin_routeur.routeur)
# # app.include_router(FilmsRouteur.routeur)

# def create_app(test_config=None):
#     app = FastAPI()

#     if test_config:
#         config_bd = test_config
#     else:
#         chemin_dotenv = Path(__file__).resolve().parent.parent / ".env"
#         load_dotenv(chemin_dotenv)
#         config_bd = {
#             "host": os.getenv("MARIADB_HOST"),
#             "user": os.getenv("MARIADB_USER"),
#             "password": os.getenv("MARIADB_PASSWORD"),
#             "database": os.getenv("MARIADB_DATABASE"),
#             "port": int(os.getenv("MARIADB_PORT", 3306))
#         }

#     dao = MagasinsDAO(config_bd)
#     service = MagasinsService(dao)
#     magasin_routeur = MagasinsRouteur(service)

#     app.include_router(magasin_routeur.routeur)
#     # app.include_router(FilmsRouteur.routeur)

#     @app.get("/")
#     def root():
#         return {"Magasins": service.lister_magasins()}

#     return app

# objet global pour Docker/Uvicorn
# app = create_app()
##############################################
def créer_app(chemin_config: Path = None):
    if chemin_config is not None:
        load_dotenv(chemin_config)
    else:
        # mode normal : .env
        dotenv_par_défaut = Path(__file__).resolve().parent.parent / ".env"
        load_dotenv(dotenv_par_défaut)

    # Construire config BD
    config_bd = {
        "host": os.getenv("MARIADB_HOST"),
        "user": os.getenv("MARIADB_USER"),
        "password": os.getenv("MARIADB_PASSWORD"),
        "database": os.getenv("MARIADB_DATABASE"),
        "port": int(os.getenv("MARIADB_PORT", 3306)),
    }

    # Créer DAO + service
    dao = MagasinsDAO(config_bd)
    service = MagasinsService(dao)

    # Création FastAPI
    app = FastAPI()

    # CORS pour tester avec un front plus tard
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_headers=["*"],
        allow_methods=["*"],
    )
    # Routes
    magasin_routeur = MagasinsRouteur(service)
    app.include_router(magasin_routeur.routeur)

    @app.get("/")
    def envoyer_saluations():
        return {"message": "Bonjour, API publique!"}

    @app.get("/role-test")
    def envoyer_saluations_authentifiée(utilisateur: dict = Depends(exiger_jeton)):
        nom = utilisateur.get("nom")
        roles = utilisateur.get("roles")
        return {"message": f"Bonjour {nom}", "roles": roles}


    @app.get("/authentification-test")
    def envoyer_saluations_role(token: dict = Depends(exiger_jeton)):
        return {"message": "Bonjour, API privée!"}
    return app


# Mode production : app exposée à uvicorn
app = créer_app()
