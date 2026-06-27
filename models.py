from sqlalchemy import Boolean, Column, Integer, String
from sqlalchemy.orm import declarative_base
 
Base = declarative_base()

class Person(Base):
    __tablename__ = "Person"
    __table_args__ = {"schema": "Person"}
 
    BusinessEntityID = Column(Integer, primary_key=True, index=True)
    PersonType = Column(String(2))
    NameStyle = Column(Boolean)
    Title = Column(String(8), nullable=True)
    FirstName = Column(String(50))
    MiddleName = Column(String(50), nullable=True)
    LastName = Column(String(50))
    Suffix = Column(String(10), nullable=True)
    EmailPromotion = Column(Integer)
