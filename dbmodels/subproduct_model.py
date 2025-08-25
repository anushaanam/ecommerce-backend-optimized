from dbmodels.productcertificates_model import ProductCertificates

from datetime import datetime

from sqlalchemy import Boolean, DateTime, Float, ForeignKey,Integer,String,Column
from sqlalchemy.orm import relationship
from baseclass import Base
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from dbmodels.category_model import Category
    from dbmodels.productcertificates_model import ProductCertificates


class SubProduct(Base):
    __tablename__ = "subproducts"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    product_id = Column(Integer, ForeignKey("categories.id"))
    price = Column(Float, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    image_link = Column(String,nullable = True)
    certificate = Column(String,nullable=True)

    product = relationship("Category", back_populates="subcategories")
#SubProduct.certificates = relationship('ProductCertificates', back_populates="getproduct")
