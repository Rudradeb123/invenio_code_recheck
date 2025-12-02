from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

# from database import SessionLocal

from app.schemas.vendors_supplier import VendorCreate, VendorUpdate, VendorResponse
from app.service.vendors_supplier import (
    create_vendor_service,
    update_vendor_service,
    get_vendor_service,
    get_all_vendors_service,
    delete_vendor_service
)

router = APIRouter()


# ---------------------- DB Dependency ---------------------- #
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ---------------------- Create Vendor ---------------------- #
@router.put("/registration", response_model=VendorResponse)
def create_vendor(
    vendor: VendorCreate,
    db: Session = Depends(get_db)
):
    return create_vendor_service(db, vendor)


# ---------------------- Update Vendor ---------------------- #
@router.post("/registration/{vendor_id}", response_model=VendorResponse)
def update_vendor(
    vendor_id: int,
    vendor: VendorUpdate,
    db: Session = Depends(get_db)
):
    return update_vendor_service(db, vendor_id, vendor)


# ---------------------- Get Single Vendor ---------------------- #
@router.get("/registration/{vendor_id}", response_model=VendorResponse)
def get_vendor(
    vendor_id: int,
    db: Session = Depends(get_db)
):
    return get_vendor_service(db, vendor_id)


# ---------------------- Get All Vendors ---------------------- #
@router.get("/company/{company_id}", response_model=List[VendorResponse])
def get_all_vendors(
    company_id: int,
    db: Session = Depends(get_db)
):
    return get_all_vendors_service(db)


# ---------------------- Delete Vendor ---------------------- #
@router.delete("/registration/{vendor_id}")
def delete_vendor(
    vendor_id: int,
    db: Session = Depends(get_db)
):
    return delete_vendor_service(db, vendor_id)
