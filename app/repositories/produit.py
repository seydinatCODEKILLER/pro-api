from sqlalchemy.orm import Session
from app.repositories.base import BaseRepository
from app.models.produit import Produit

class ProduitRepository(BaseRepository[Produit]):
    def __init__(self, db: Session):
        super().__init__(Produit, db)

    def increment_stock(self, produit_id: int, quantite: int) -> Produit:
        produit = self.find_by_id(produit_id)
        if not produit:
            raise ValueError(f"Produit avec l'id {produit_id} introuvable.")
        produit.quantite_en_stock += quantite
        self.db.commit()
        self.db.refresh(produit)
        return produit
