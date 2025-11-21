from fastapi import FastAPI
from app.routers import auth
from app.database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(title="4Fun API")

app.include_router(auth.router)

@app.get("/")
def root():
    return {"status": "API da 4Fun está funcionando!"}
