import cloudinary.uploader
from fastapi import HTTPException, status, UploadFile
from sqlalchemy.orm import Session
from app.repositories.produit import ProduitRepository
import app.core.cloudinary_config  

class ProduitService:
    def __init__(self, db: Session):
        self.repo = ProduitRepository(db)

    def create(self, data: dict, file: UploadFile | None = None):
        if file:
            contents = file.file.read()
            result = cloudinary.uploader.upload(contents, folder="gestion_approvisionnement")
            data["image"] = result.get("secure_url")
        return self.repo.create(data)

    def get_all(self):
        return self.repo.find_all()

    def get_by_id(self, id: int):
        produit = self.repo.find_by_id(id)
        if not produit:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Aucun produit trouvé avec l'id {id}."
            )
        return produit

    def update(self, id: int, data: dict, file: UploadFile | None = None):
        self.get_by_id(id)
        if file:
            contents = file.file.read()
            result = cloudinary.uploader.upload(contents, folder="gestion_approvisionnement")
            data["image"] = result.get("secure_url")
        return self.repo.update(id, data)

    def delete(self, id: int):
        self.get_by_id(id)
        self.repo.delete(id)
        return {"message": "Produit supprimé avec succès."}
