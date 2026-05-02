from pydantic import BaseModel, field_validator
from typing import Optional
from datetime import datetime
from app.schemas.fournisseur import FournisseurResponseSchema
from app.schemas.produit import ProduitResponseSchema

class ApprovisionnementCreateSchema(BaseModel):
    quantite: int
    fournisseur_id: int
    produit_id: int

    @field_validator("quantite")
    @classmethod
    def quantite_positive(cls, v):
        if v <= 0:
            raise ValueError("La quantité doit être un entier positif supérieur à zéro.")
        return v

    @field_validator("fournisseur_id")
    @classmethod
    def fournisseur_id_valide(cls, v):
        if v <= 0:
            raise ValueError("L'identifiant du fournisseur doit être un entier positif.")
        return v

    @field_validator("produit_id")
    @classmethod
    def produit_id_valide(cls, v):
        if v <= 0:
            raise ValueError("L'identifiant du produit doit être un entier positif.")
        return v

class ApprovisionnementResponseSchema(BaseModel):
    id: int
    date: datetime
    quantite: int
    fournisseur_id: int
    produit_id: int
    fournisseur: Optional[FournisseurResponseSchema] = None
    produit: Optional[ProduitResponseSchema] = None

    model_config = {"from_attributes": True}
