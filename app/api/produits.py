from fastapi import APIRouter, Depends, UploadFile, File, Form
from sqlalchemy.orm import Session
from typing import List, Optional
from app.core.database import get_db
from app.api.deps import get_current_user
from app.schemas.produit import ProduitResponseSchema
from app.services.produit import ProduitService

router = APIRouter(
    prefix="/api/produits",
    tags=["Produits"],
    dependencies=[Depends(get_current_user)],
)


@router.post(
    "/",
    response_model=ProduitResponseSchema,
    status_code=201,
    summary="Créer un produit (avec image optionnelle)",
)
def create_produit(
    libelle: str = Form(..., description="Libellé du produit"),
    prix_unitaire: float = Form(..., description="Prix unitaire (doit être > 0)"),
    quantite_en_stock: Optional[int] = Form(0, description="Quantité initiale en stock"),
    image: Optional[UploadFile] = File(None, description="Image du produit (optionnel)"),
    db: Session = Depends(get_db),
):
    """
    Crée un nouveau produit. L'image est **optionnelle** et sera uploadée sur Cloudinary.
    Ce endpoint utilise `multipart/form-data` pour permettre l'envoi d'un fichier.
    """
    data = {
        "libelle": libelle,
        "prix_unitaire": prix_unitaire,
        "quantite_en_stock": quantite_en_stock or 0,
    }
    return ProduitService(db).create(data, file=image)


@router.get(
    "/",
    response_model=List[ProduitResponseSchema],
    summary="Lister tous les produits",
)
def get_all_produits(db: Session = Depends(get_db)):
    """Retourne la liste de tous les produits."""
    return ProduitService(db).get_all()


@router.get(
    "/{id}",
    response_model=ProduitResponseSchema,
    summary="Obtenir un produit par ID",
)
def get_produit(id: int, db: Session = Depends(get_db)):
    """Retourne un produit par son identifiant."""
    return ProduitService(db).get_by_id(id)


@router.put(
    "/{id}",
    response_model=ProduitResponseSchema,
    summary="Modifier un produit",
)
def update_produit(
    id: int,
    libelle: Optional[str] = Form(None),
    prix_unitaire: Optional[float] = Form(None),
    quantite_en_stock: Optional[int] = Form(None),
    image: Optional[UploadFile] = File(None),
    db: Session = Depends(get_db),
):
    """Met à jour un produit existant. Tous les champs sont optionnels."""
    data = {}
    if libelle is not None:
        data["libelle"] = libelle
    if prix_unitaire is not None:
        data["prix_unitaire"] = prix_unitaire
    if quantite_en_stock is not None:
        data["quantite_en_stock"] = quantite_en_stock
    return ProduitService(db).update(id, data, file=image)


@router.delete(
    "/{id}",
    status_code=200,
    summary="Supprimer un produit",
)
def delete_produit(id: int, db: Session = Depends(get_db)):
    """Supprime un produit par son identifiant."""
    return ProduitService(db).delete(id)
