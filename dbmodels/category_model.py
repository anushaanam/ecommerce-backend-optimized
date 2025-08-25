
from datetime import datetime

from sqlalchemy import Boolean, DateTime, ForeignKey,Integer,String,Column
from sqlalchemy.orm import relationship
from baseclass import Base


class Category(Base):
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False, unique=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    parent_id = Column(Integer, ForeignKey('categories.id'), nullable=True)


Category.subcategories = relationship("SubProduct", back_populates="product")
    