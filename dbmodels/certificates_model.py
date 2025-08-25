from datetime import datetime

from sqlalchemy import Boolean, DateTime, Float, ForeignKey,Integer,String,Column
from sqlalchemy.orm import relationship
from baseclass import Base
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from dbmodels.productcertificates_model import ProductCertificates



class Certificates(Base):
    __tablename__ = "certificates"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)

Certificates.product = relationship("ProductCertificates")
   
    