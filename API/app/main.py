from fastapi import FastAPI
from app.interface.Routeurs import FilmsRouteur

app = FastAPI()


@app.get("/")
def root():
    return {"message": "Got our container to work"}

app.include_router(FilmsRouteur.router, prefix="/films", tags=["Films"])