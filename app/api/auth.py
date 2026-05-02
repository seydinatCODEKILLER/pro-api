from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.auth import RegisterSchema, LoginSchema, TokenSchema
from app.services.auth import AuthService

router = APIRouter(prefix="/api/auth", tags=["Authentification"])


@router.post(
    "/register",
    status_code=201,
    summary="Inscription d'un nouvel utilisateur",
)
def register(body: RegisterSchema, db: Session = Depends(get_db)):
    """
    Crée un nouveau compte utilisateur.
    - **email** : Adresse email valide (doit être unique)
    - **password** : Mot de passe (minimum 6 caractères recommandé)
    """
    service = AuthService(db)
    return service.register(email=body.email, password=body.password)


@router.post(
    "/login",
    response_model=TokenSchema,
    summary="Connexion et obtention du token JWT",
)
def login(body: LoginSchema, db: Session = Depends(get_db)):
    """
    Authentifie un utilisateur et retourne un **token JWT Bearer**.
    Copiez ce token et cliquez sur **Authorize** en haut pour accéder aux endpoints protégés.
    """
    service = AuthService(db)
    return service.login(email=body.email, password=body.password)
