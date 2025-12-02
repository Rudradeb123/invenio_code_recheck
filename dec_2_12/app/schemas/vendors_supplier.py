from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import date


# Statutory Details
class StatutoryDetailsBase(BaseModel):
    gstin: str
    pan: str
    bank_name: str
    branch: str
    account_number: str
    ifsc_code: str

class StatutoryDetailsUpdate(BaseModel):
    gstin: Optional[str]
    pan: Optional[str]
    bank_name: Optional[str]
    branch: Optional[str]
    account_number: Optional[str]
    ifsc_code: Optional[str]

class StatutoryDetailsResponse(StatutoryDetailsBase):
    id: int

    class Config:
        from_attributes = True


# Contact Person
class ContactPersonBase(BaseModel):
    name: str
    designation: str
    mobile: str
    email: EmailStr
    owner_photo: Optional[str] = None

class ContactPersonUpdate(BaseModel):
    name: Optional[str]
    designation: Optional[str]
    mobile: Optional[str]
    email: Optional[EmailStr]
    owner_photo: Optional[str]

class ContactPersonResponse(ContactPersonBase):
    id: int

    class Config:
        from_attributes = True



# Contract Details
class ContractDetailsBase(BaseModel):
    from_date: Optional[date] = None
    to_date: Optional[date] = None

class ContractDetailsUpdate(BaseModel):
    from_date: Optional[date]
    to_date: Optional[date]

class ContractDetailsResponse(ContractDetailsBase):
    id: int

    class Config:
        from_attributes = True


# Documents
class DocumentBase(BaseModel):
    document_type: str
    document_id: Optional[str] = None
    file_type: str
    file_path: Optional[str] = None

class DocumentUpdate(BaseModel):
    document_type: Optional[str]
    document_id: Optional[str]
    file_type: Optional[str]
    file_path: Optional[str]

class DocumentResponse(DocumentBase):
    id: int

    class Config:
        from_attributes = True


# Vendor Base
class VendorBase(BaseModel):
    vendor_name: str
    vendor_code: Optional[str] = None
    address_line1: str
    address_line2: Optional[str] = None
    city: str
    state: str
    pin_code: str
    country: str
    phone: str
    mobile: str
    email: EmailStr
    whatsapp: Optional[str] = None



# Vendor Create
class VendorCreate(VendorBase):
    statutory: StatutoryDetailsBase
    contact_person: ContactPersonBase
    contract: Optional[ContractDetailsBase] = None
    documents: Optional[List[DocumentBase]] = []


# Vendor Update (Nested)
class VendorUpdate(BaseModel):
    vendor_name: Optional[str]
    vendor_code: Optional[str]
    address_line1: Optional[str]
    address_line2: Optional[str]
    city: Optional[str]
    state: Optional[str]
    pin_code: Optional[str]
    country: Optional[str]
    phone: Optional[str]
    mobile: Optional[str]
    email: Optional[EmailStr]
    whatsapp: Optional[str]

    # nested updates
    statutory: Optional[StatutoryDetailsUpdate]
    contact_person: Optional[ContactPersonUpdate]
    contract: Optional[ContractDetailsUpdate]
    documents: Optional[List[DocumentUpdate]]



# Vendor Response
class VendorResponse(VendorBase):
    id: int
    statutory: StatutoryDetailsResponse
    contact_person: ContactPersonResponse
    contract: Optional[ContractDetailsResponse]
    documents: List[DocumentResponse] = []

    class Config:
        from_attributes = True
