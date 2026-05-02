from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.orm import relationship
from app.core.database import Base

class Produit(Base):
    __tablename__ = "produits"

    id = Column(Integer, primary_key=True, index=True)
    libelle = Column(String, nullable=False)
    prix_unitaire = Column(Float, nullable=False)
    quantite_en_stock = Column(Integer, default=0, nullable=False)
    image = Column(String, nullable=True)

    approvisionnements = relationship("Approvisionnement", back_populates="produit")
