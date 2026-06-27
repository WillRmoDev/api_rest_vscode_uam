from typing import Optional
 
from pydantic import BaseModel, ConfigDict
 
 
class PersonOut(BaseModel):
    BusinessEntityID: int
    PersonType: Optional[str] = None
    Title: Optional[str] = None
    FirstName: str
    MiddleName: Optional[str] = None
    LastName: str
    Suffix: Optional[str] = None
    EmailPromotion: int
 
    model_config = ConfigDict(from_attributes=True)
