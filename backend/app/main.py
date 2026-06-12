from fastapi import FastAPI
from .database import engine
from .model import Base, Supplier
from fastapi import Depends
from sqlalchemy.orm import Session
from .database import get_db
from .scheme import SupplierCreate
from fastapi import HTTPException

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/")
def home():
    return {"message": "AI Supplier Assistant API"}

@app.get("/suppliers")
def get_suppliers(db: Session = Depends(get_db)):
    suppliers = db.query(Supplier).all()
    return suppliers

@app.post("/suppliers")
def create_supplier(
    supplier: SupplierCreate,
    db: Session = Depends(get_db)
):
    new_supplier = Supplier(
        name=supplier.name,
        country=supplier.country,
        phone=supplier.phone,
        email=supplier.email
    )

    db.add(new_supplier)
    db.commit()
    db.refresh(new_supplier)

    return new_supplier

@app.get("/suppliers/{supplier_id}")
def get_supplier(
    supplier_id: int,
    db: Session = Depends(get_db)
):
    supplier = db.query(Supplier).filter(
        Supplier.id == supplier_id
    ).first()

    if not supplier:
        return {"message": "Supplier not found"}

    return supplier

@app.put("/suppliers/{supplier_id}")
def update_supplier(
    supplier_id: int,
    supplier: SupplierCreate,
    db: Session = Depends(get_db)
):
    existing_supplier = db.query(Supplier).filter(Supplier.id == supplier_id).first()

    if not existing_supplier:
        raise HTTPException(
    status_code=404,
    detail="Supplier not found"
)

    existing_supplier.name = supplier.name
    existing_supplier.country = supplier.country
    existing_supplier.phone = supplier.phone
    existing_supplier.email = supplier.email

    db.commit()
    db.refresh(existing_supplier)

    return existing_supplier

@app.delete("/suppliers/{supplier_id}")
def delete_supplier(
    supplier_id: int,
    db: Session = Depends(get_db)
):
    existing_supplier = db.query(Supplier).filter(Supplier.id == supplier_id).first()

    if not existing_supplier:
        raise HTTPException(
    status_code=404,
    detail="Supplier not found"
)

    db.delete(existing_supplier)
    db.commit()

    return {"message": "Supplier deleted successfully"}
