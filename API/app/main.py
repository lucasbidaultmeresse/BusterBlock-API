from fastapi import FastAPI, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.interface.Routeurs import FilmsRouteur

app = FastAPI()


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request, exc):
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={"detail": "Requête invalide. Veuillez vérifier les paramètres."},
    )


@app.get("/")
def root():
    return {"message": "Got our container to work"}


app.include_router(FilmsRouteur.router, prefix="/films", tags=["Films"])
