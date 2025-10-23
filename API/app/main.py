from fastapi import FastAPI

app = FastAPI()


@app.get("/")
async def root():
    return {"message": "Got our container to work"}