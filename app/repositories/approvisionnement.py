from sqlalchemy.orm import Session, joinedload
from app.repositories.base import BaseRepository
from app.models.approvisionnement import Approvisionnement
from app.models.produit import Produit

class ApprovisionnementRepository(BaseRepository[Approvisionnement]):
    def __init__(self, db: Session):
        super().__init__(Approvisionnement, db)

    def create_with_stock(self, data: dict) -> Approvisionnement:
        """Crée un approvisionnement ET incrémente le stock du produit dans une transaction."""
        produit = self.db.query(Produit).filter(Produit.id == data["produit_id"]).first()
        if not produit:
            raise ValueError(f"Aucun produit trouvé avec l'id {data['produit_id']}.")

        approvisionnement = Approvisionnement(**data)
        self.db.add(approvisionnement)
        produit.quantite_en_stock += data["quantite"]
        self.db.commit()
        self.db.refresh(approvisionnement)
        return approvisionnement

    def find_all(self, **kwargs):
        return (
            self.db.query(Approvisionnement)
            .options(
                joinedload(Approvisionnement.fournisseur),
                joinedload(Approvisionnement.produit),
            )
            .all()
        )

    def find_by_id(self, id: int):
        return (
            self.db.query(Approvisionnement)
            .options(
                joinedload(Approvisionnement.fournisseur),
                joinedload(Approvisionnement.produit),
            )
            .filter(Approvisionnement.id == id)
            .first()
        )
