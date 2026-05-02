from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.repositories.approvisionnement import ApprovisionnementRepository
from app.repositories.fournisseur import FournisseurRepository

class ApprovisionnementService:
    def __init__(self, db: Session):
        self.repo = ApprovisionnementRepository(db)
        self.fournisseur_repo = FournisseurRepository(db)

    def create(self, data: dict):
        
        fournisseur = self.fournisseur_repo.find_by_id(data["fournisseur_id"])
        if not fournisseur:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Aucun fournisseur trouvé avec l'id {data['fournisseur_id']}."
            )
        try:
            return self.repo.create_with_stock(data)
        except ValueError as e:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))

    def get_all(self):
        return self.repo.find_all()

    def get_by_id(self, id: int):
        appro = self.repo.find_by_id(id)
        if not appro:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Aucun approvisionnement trouvé avec l'id {id}."
            )
        return appro

    def delete(self, id: int):
        self.get_by_id(id)
        self.repo.delete(id)
        return {"message": "Approvisionnement supprimé avec succès."}
