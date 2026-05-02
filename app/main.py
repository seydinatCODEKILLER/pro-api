from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import ValidationError

# Import des modèles pour créer les tables automatiquement
from app.core.database import engine
import app.models  
from app.core.database import Base

from app.api import auth, fournisseurs, produits, approvisionnements

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="API Gestion des Approvisionnements",
    description=(
        "API RESTful pour gérer les approvisionnements d'une boutique.\n\n"
    ),
    version="1.0.0",
    contact={"name": "Gestion Approvisionnement"},
)

# Middleware CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.exception_handler(ValidationError)
async def validation_exception_handler(request: Request, exc: ValidationError):
    errors = []
    for error in exc.errors():
        errors.append({
            "champ": " -> ".join(str(loc) for loc in error["loc"]),
            "message": error["msg"],
        })
    return JSONResponse(status_code=422, content={"erreurs": errors})

# Enregistrement des routeurs
app.include_router(auth.router)
app.include_router(fournisseurs.router)
app.include_router(produits.router)
app.include_router(approvisionnements.router)


@app.get("/", tags=["Accueil"], summary="Vérification de l'état de l'API")
def root():
    return {
        "message": "Bienvenue sur l'API Gestion des Approvisionnements",
        "documentation": "/docs",
        "version": "1.0.0",
    }
