""" from fastapi import FastAPI, Depends
from app.Interface.Routeurs import MagasinsRouteur , FilmsRouteur
import os
from pathlib import Path
from dotenv import load_dotenv
from app.Interface.Routeurs.MagasinsRouteur import MagasinsRouteur
from app.AccesAuxDonnees.DAO.MagasinsDAO import MagasinsDAO
from app.Metier.Services.MagasinsService import MagasinsService
from fastapi.middleware.cors import CORSMiddleware
from app.Interface.Securite.auth0 import exiger_jeton #, exiger_role

from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.Interface.Routeurs import FilmsRouteur
from app.AccesAuxDonnees.DAO.FilmsDAO import FilmsDAO
from app.Metier.Services.FilmsService import FilmService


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
    app.include_router(FilmsRouteur.router)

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

    # @app.exception_handler(RequestValidationError)
    # async def validation_exception_handler(request, exc):
    #     return JSONResponse(
    #         status_code=status.HTTP_400_BAD_REQUEST,
    #         content={"detail": "Requête invalide. Veuillez vérifier les paramètres."},
    #     )



# Mode production : app exposée à uvicorn
app = créer_app()
 """
 
 
from fastapi import FastAPI, Depends
from pathlib import Path
import os
from dotenv import load_dotenv

from fastapi.middleware.cors import CORSMiddleware

from app.Interface.Securite.auth0 import exiger_jeton
from app.Interface.Routeurs.MagasinsRouteur import MagasinsRouteur
from app.Interface.Routeurs.FilmsRouteur import router as films_router

from app.AccesAuxDonnees.DAO.MagasinsDAO import MagasinsDAO
from app.Metier.Services.MagasinsService import MagasinsService


def créer_app(chemin_config: Path = None):
    if chemin_config:
        load_dotenv(chemin_config)
    else:
        dotenv_path = Path(__file__).resolve().parent.parent / ".env"
        load_dotenv(dotenv_path)

    config_bd = {
        "host": os.getenv("MARIADB_HOST"),
        "user": os.getenv("MARIADB_USER"),
        "password": os.getenv("MARIADB_PASSWORD"),
        "database": os.getenv("MARIADB_DATABASE"),
        "port": int(os.getenv("MARIADB_PORT", 3306)),
    }

    magasin_dao = MagasinsDAO(config_bd)
    magasin_service = MagasinsService(magasin_dao)

    app = FastAPI()

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # ROUTERS
    app.include_router(MagasinsRouteur(magasin_service).routeur)
    app.include_router(films_router)

    @app.get("/")
    def racine():
        return {"message": "Bonjour, API publique!"}

    @app.get("/role-test")
    def role_test(user: dict = Depends(exiger_jeton)):
        return {"message": f"Bonjour {user.get('nom')}", "roles": user.get("roles")}

    return app


app = créer_app()
