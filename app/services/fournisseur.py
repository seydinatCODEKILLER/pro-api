from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.repositories.fournisseur import FournisseurRepository

class FournisseurService:
    def __init__(self, db: Session):
        self.repo = FournisseurRepository(db)

    def create(self, data: dict):
        existing = self.repo.find_by_telephone(data["telephone"])
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Un fournisseur avec ce numéro de téléphone existe déjà."
            )
        return self.repo.create(data)

    def get_all(self):
        return self.repo.find_all()

    def get_by_id(self, id: int):
        fournisseur = self.repo.find_by_id(id)
        if not fournisseur:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Aucun fournisseur trouvé avec l'id {id}."
            )
        return fournisseur

    def update(self, id: int, data: dict):
        self.get_by_id(id)  # Vérifie l'existence
        if data.get("telephone"):
            existing = self.repo.find_by_telephone(data["telephone"])
            if existing and existing.id != id:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Ce numéro de téléphone est déjà utilisé par un autre fournisseur."
                )
        return self.repo.update(id, data)

    def delete(self, id: int):
        self.get_by_id(id)
        self.repo.delete(id)
        return {"message": "Fournisseur supprimé avec succès."}
