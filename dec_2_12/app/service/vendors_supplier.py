from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.schemas.vendors_supplier import VendorCreate, VendorUpdate
from app.db.models.vendors_supplier import Vendor, StatutoryDetails, ContactPerson, ContractDetails


# CREATE VENDOR
def create_vendor_service(db: Session, vendor: VendorCreate):

    # 1. Statutory Details
    statutory = StatutoryDetails(**vendor.statutory.dict())
    db.add(statutory)
    db.commit()
    db.refresh(statutory)

    # 2. Contact Person
    contact = ContactPerson(**vendor.contact_person.dict())
    db.add(contact)
    db.commit()
    db.refresh(contact)

    # 3. Contract Details (Optional)
    contract = None
    if vendor.contract:
        contract = ContractDetails(**vendor.contract.dict())
        db.add(contract)
        db.commit()
        db.refresh(contract)

    # 4. Vendor
    db_vendor = Vendor(
        vendor_name=vendor.vendor_name,
        vendor_code=vendor.vendor_code,
        address_line1=vendor.address_line1,
        address_line2=vendor.address_line2,
        city=vendor.city,
        state=vendor.state,
        pin_code=vendor.pin_code,
        country=vendor.country,
        phone=vendor.phone,
        mobile=vendor.mobile,
        email=vendor.email,
        whatsapp=vendor.whatsapp,
        statutory_id=statutory.id,
        contact_person_id=contact.id,
        contract_id=contract.id if contract else None
    )

    db.add(db_vendor)
    db.commit()
    db.refresh(db_vendor)

    return db_vendor


# UPDATE VENDOR (WITH NESTED UPDATES)
def update_vendor_service(db: Session, vendor_id: int, vendor: VendorUpdate):
    db_vendor = db.query(Vendor).filter(Vendor.id == vendor_id).first()

    if not db_vendor:
        raise HTTPException(status_code=404, detail="Vendor not found")


    for key, value in vendor.dict(exclude_unset=True, exclude={"statutory", "contact_person", "contract"}).items():
        setattr(db_vendor, key, value)

    
    if vendor.statutory:
        for key, value in vendor.statutory.dict(exclude_unset=True).items():
            setattr(db_vendor.statutory, key, value)

    
    if vendor.contact_person:
        for key, value in vendor.contact_person.dict(exclude_unset=True).items():
            setattr(db_vendor.contact_person, key, value)

    
    if vendor.contract:
        if db_vendor.contract:  
            for key, value in vendor.contract.dict(exclude_unset=True).items():
                setattr(db_vendor.contract, key, value)
        else:
            
            new_contract = ContractDetails(**vendor.contract.dict())
            db.add(new_contract)
            db.commit()
            db.refresh(new_contract)
            db_vendor.contract_id = new_contract.id

    db.commit()
    db.refresh(db_vendor)

    return db_vendor


# GET VENDOR BY ID
def get_vendor_service(db: Session, vendor_id: int):
    vendor = db.query(Vendor).filter(Vendor.id == vendor_id).first()

    if not vendor:
        raise HTTPException(status_code=404, detail="Vendor not found")

    return vendor



# GET ALL VENDORS
def get_all_vendors_service(db: Session):
    return db.query(Vendor).all()


# DELETE VENDOR
def delete_vendor_service(db: Session, vendor_id: int):
    vendor = db.query(Vendor).filter(Vendor.id == vendor_id).first()

    if not vendor:
        raise HTTPException(status_code=404, detail="Vendor not found")

    db.delete(vendor)
    db.commit()

    return {"detail": "Vendor deleted successfully"}
