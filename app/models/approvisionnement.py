from sqlalchemy import Column, Integer, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from app.core.database import Base
from datetime import datetime

class Approvisionnement(Base):
    __tablename__ = "approvisionnements"

    id = Column(Integer, primary_key=True, index=True)
    date = Column(DateTime, default=datetime.utcnow, nullable=False)
    quantite = Column(Integer, nullable=False)
    fournisseur_id = Column(Integer, ForeignKey("fournisseurs.id"), nullable=False)
    produit_id = Column(Integer, ForeignKey("produits.id"), nullable=False)

    fournisseur = relationship("Fournisseur", back_populates="approvisionnements")
    produit = relationship("Produit", back_populates="approvisionnements")
