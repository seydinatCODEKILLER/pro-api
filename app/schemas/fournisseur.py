import re
from pydantic import BaseModel, field_validator, model_validator
from typing import Optional

PHONE_REGEX = re.compile(r"^\+221(76|77|78)\d{7}$")

class FournisseurCreateSchema(BaseModel):
    nom: str
    telephone: str
    adresse: str

    @field_validator("nom")
    @classmethod
    def nom_not_empty(cls, v):
        if not v or not v.strip():
            raise ValueError("Le champ nom est obligatoire et ne peut pas être vide.")
        return v.strip()

    @field_validator("telephone")
    @classmethod
    def telephone_valide(cls, v):
        if not PHONE_REGEX.match(v):
            raise ValueError(
                "Le numéro de téléphone est invalide. Il doit commencer par +221 suivi de 76, 77 ou 78 et 7 chiffres (ex: +221761234567)."
            )
        return v

    @field_validator("adresse")
    @classmethod
    def adresse_not_empty(cls, v):
        if not v or not v.strip():
            raise ValueError("Le champ adresse est obligatoire et ne peut pas être vide.")
        return v.strip()

class FournisseurUpdateSchema(BaseModel):
    nom: Optional[str] = None
    telephone: Optional[str] = None
    adresse: Optional[str] = None

    @field_validator("telephone")
    @classmethod
    def telephone_valide(cls, v):
        if v is not None and not PHONE_REGEX.match(v):
            raise ValueError(
                "Le numéro de téléphone est invalide. Il doit commencer par +221 suivi de 76, 77 ou 78 et 7 chiffres."
            )
        return v

class FournisseurResponseSchema(BaseModel):
    id: int
    nom: str
    telephone: str
    adresse: str

    model_config = {"from_attributes": True}
