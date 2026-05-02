from sqlalchemy.orm import Session
from app.repositories.base import BaseRepository
from app.models.fournisseur import Fournisseur

class FournisseurRepository(BaseRepository[Fournisseur]):
    def __init__(self, db: Session):
        super().__init__(Fournisseur, db)

    def find_by_telephone(self, telephone: str):
        return self.db.query(Fournisseur).filter(Fournisseur.telephone == telephone).first()
