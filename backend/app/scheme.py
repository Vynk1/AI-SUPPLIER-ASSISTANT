from pydantic import BaseModel

class SupplierCreate(BaseModel):
    name: str
    country:str
    phone: str
    email: str

class SupplierResponse(BaseModel):
    id: int
    name: str
    country: str
    phone: str
    email: str

    class Config:
        from_attributes = True