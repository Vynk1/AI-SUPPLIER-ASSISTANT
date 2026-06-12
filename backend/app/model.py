from sqlalchemy import Column, Integer, String
from .database import Base

class Supplier(Base):
    __tablename__ = "suppliers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    country = Column(String)
    phone = Column(String)
    email = Column(String)