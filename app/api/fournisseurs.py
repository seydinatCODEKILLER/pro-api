from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.api.deps import get_current_user
from app.schemas.fournisseur import (
    FournisseurCreateSchema,
    FournisseurUpdateSchema,
    FournisseurResponseSchema,
)
from app.services.fournisseur import FournisseurService

router = APIRouter(
    prefix="/api/fournisseurs",
    tags=["Fournisseurs"],
    dependencies=[Depends(get_current_user)],
)


@router.post(
    "/",
    response_model=FournisseurResponseSchema,
    status_code=201,
    summary="Créer un fournisseur",
)
def create_fournisseur(body: FournisseurCreateSchema, db: Session = Depends(get_db)):
    """
    Crée un nouveau fournisseur.
    - **nom** : Nom du fournisseur (obligatoire)
    - **telephone** : Numéro au format `+221XXXXXXXXX` (76, 77 ou 78)
    - **adresse** : Adresse du fournisseur (obligatoire)
    """
    return FournisseurService(db).create(body.model_dump())


@router.get(
    "/",
    response_model=List[FournisseurResponseSchema],
    summary="Lister tous les fournisseurs",
)
def get_all_fournisseurs(db: Session = Depends(get_db)):
    """Retourne la liste de tous les fournisseurs."""
    return FournisseurService(db).get_all()


@router.get(
    "/{id}",
    response_model=FournisseurResponseSchema,
    summary="Obtenir un fournisseur par ID",
)
def get_fournisseur(id: int, db: Session = Depends(get_db)):
    """Retourne un fournisseur par son identifiant."""
    return FournisseurService(db).get_by_id(id)


@router.put(
    "/{id}",
    response_model=FournisseurResponseSchema,
    summary="Modifier un fournisseur",
)
def update_fournisseur(id: int, body: FournisseurUpdateSchema, db: Session = Depends(get_db)):
    """Met à jour les informations d'un fournisseur existant."""
    return FournisseurService(db).update(id, body.model_dump(exclude_none=True))


@router.delete(
    "/{id}",
    status_code=200,
    summary="Supprimer un fournisseur",
)
def delete_fournisseur(id: int, db: Session = Depends(get_db)):
    """Supprime un fournisseur par son identifiant."""
    return FournisseurService(db).delete(id)
