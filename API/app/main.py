from fastapi import FastAPI
from app.Interface.Routeurs import MagasinsRouteur, FilmsRouteur
import os
from pathlib import Path
from dotenv import load_dotenv
from app.Interface.Routeurs.MagasinsRouteur import MagasinsRouteur
from app.AccesAuxDonnees.DAO.MagasinsDAO import MagasinsDAO
from app.Metier.Services.MagasinsService import MagasinsService

chemin_dotenv = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(chemin_dotenv)

config_bd = {
    "host": os.getenv("MARIADB_HOST"),
    "user": os.getenv("MARIADB_USER"),
    "password": os.getenv("MARIADB_PASSWORD"),
    "database": os.getenv("MARIADB_DATABASE"),
    "port": int(os.getenv("MARIADB_PORT", 3306))
}

dao = MagasinsDAO(config_bd)
service = MagasinsService(dao)
magasin_routeur = MagasinsRouteur(service)

app = FastAPI()


@app.get("/")
def root():
    return {"Magasins" : service.lister_magasins()}

app.include_router(magasin_routeur.routeur)
# app.include_router(FilmsRouteur.routeur)
