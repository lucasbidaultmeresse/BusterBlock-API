from fastapi import FastAPI
from app.Interface.Routeurs import MagasinsRouteur, FilmsRouteur

app = FastAPI()


@app.get("/")
def root():
    return {"Magasins" : MagasinsRouteur.magasins}

app.include_router(MagasinsRouteur.router)
# app.include_router(FilmsRouteur.router)