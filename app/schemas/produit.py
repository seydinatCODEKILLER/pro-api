from pydantic import BaseModel, field_validator
from typing import Optional

class ProduitCreateSchema(BaseModel):
    libelle: str
    prix_unitaire: float
    quantite_en_stock: Optional[int] = 0

    @field_validator("libelle")
    @classmethod
    def libelle_not_empty(cls, v):
        if not v or not v.strip():
            raise ValueError("Le champ libellé est obligatoire et ne peut pas être vide.")
        return v.strip()

    @field_validator("prix_unitaire")
    @classmethod
    def prix_positif(cls, v):
        if v <= 0:
            raise ValueError("Le prix unitaire doit être un nombre positif supérieur à zéro.")
        return v

    @field_validator("quantite_en_stock")
    @classmethod
    def stock_non_negatif(cls, v):
        if v is not None and v < 0:
            raise ValueError("La quantité en stock ne peut pas être négative.")
        return v

class ProduitUpdateSchema(BaseModel):
    libelle: Optional[str] = None
    prix_unitaire: Optional[float] = None
    quantite_en_stock: Optional[int] = None

    @field_validator("prix_unitaire")
    @classmethod
    def prix_positif(cls, v):
        if v is not None and v <= 0:
            raise ValueError("Le prix unitaire doit être un nombre positif supérieur à zéro.")
        return v

    @field_validator("quantite_en_stock")
    @classmethod
    def stock_non_negatif(cls, v):
        if v is not None and v < 0:
            raise ValueError("La quantité en stock ne peut pas être négative.")
        return v

class ProduitResponseSchema(BaseModel):
    id: int
    libelle: str
    prix_unitaire: float
    quantite_en_stock: int
    image: Optional[str] = None

    model_config = {"from_attributes": True}
