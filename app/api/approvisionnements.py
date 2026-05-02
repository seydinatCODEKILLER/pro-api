from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.api.deps import get_current_user
from app.schemas.approvisionnement import (
    ApprovisionnementCreateSchema,
    ApprovisionnementResponseSchema,
)
from app.services.approvisionnement import ApprovisionnementService

router = APIRouter(
    prefix="/api/approvisionnements",
    tags=["Approvisionnements"],
    dependencies=[Depends(get_current_user)],
)


@router.post(
    "/",
    response_model=ApprovisionnementResponseSchema,
    status_code=201,
    summary="Créer un approvisionnement",
)
def create_approvisionnement(
    body: ApprovisionnementCreateSchema,
    db: Session = Depends(get_db),
):
    """
    Crée un approvisionnement et **incrémente automatiquement** le stock du produit.
    - **quantite** : Quantité à approvisionner (doit être > 0)
    - **fournisseur_id** : ID d'un fournisseur existant
    - **produit_id** : ID d'un produit existant
    """
    return ApprovisionnementService(db).create(body.model_dump())


@router.get(
    "/",
    response_model=List[ApprovisionnementResponseSchema],
    summary="Lister tous les approvisionnements",
)
def get_all_approvisionnements(db: Session = Depends(get_db)):
    """Retourne tous les approvisionnements avec les détails du fournisseur et du produit."""
    return ApprovisionnementService(db).get_all()


@router.get(
    "/{id}",
    response_model=ApprovisionnementResponseSchema,
    summary="Obtenir un approvisionnement par ID",
)
def get_approvisionnement(id: int, db: Session = Depends(get_db)):
    """Retourne un approvisionnement par son identifiant."""
    return ApprovisionnementService(db).get_by_id(id)


@router.delete(
    "/{id}",
    status_code=200,
    summary="Supprimer un approvisionnement",
)
def delete_approvisionnement(id: int, db: Session = Depends(get_db)):
    """Supprime un approvisionnement par son identifiant."""
    return ApprovisionnementService(db).delete(id)
