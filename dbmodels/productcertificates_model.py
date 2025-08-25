from datetime import datetime

from sqlalchemy import Boolean, DateTime, Float, ForeignKey,Integer,String,Column
from sqlalchemy.orm import relationship
from baseclass import Base
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from dbmodels.subproduct_model import SubProduct
    from dbmodels.certificates_model import Certificates


class ProductCertificates(Base):
    __tablename__ = "productcertificates"

    id = Column(Integer, primary_key=True, index=True)
   
    product_id = Column(Integer, ForeignKey("subproducts.id"))
    certificate_id = Column(Integer, ForeignKey("certificates.id"))
    
#ProductCertificates.certificate = relationship("Certificates", back_populates="product")
ProductCertificates.getproduct = relationship("SubProduct")
