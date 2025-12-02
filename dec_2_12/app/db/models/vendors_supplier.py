from sqlalchemy import Column, Integer, String, ForeignKey, Date
from sqlalchemy.orm import relationship
from app.db.base_class import Base


class StatutoryDetails(Base):
    __tablename__ = "statutory_details"

    id = Column(Integer, primary_key=True, index=True)
    gstin = Column(String, nullable=False)
    pan = Column(String, nullable=False)
    bank_name = Column(String, nullable=False)
    branch = Column(String, nullable=False)
    account_number = Column(String, nullable=False)
    ifsc_code = Column(String, nullable=False)


class ContactPerson(Base):
    __tablename__ = "contact_persons"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    designation = Column(String, nullable=False)
    mobile = Column(String, nullable=False)
    email = Column(String, nullable=False)
    owner_photo = Column(String, nullable=True)  # file path for photo


class ContractDetails(Base):
    __tablename__ = "contract_details"

    id = Column(Integer, primary_key=True, index=True)
    from_date = Column(Date, nullable=True)
    to_date = Column(Date, nullable=True)


class Vendor(Base):
    __tablename__ = "vendors"

    id = Column(Integer, primary_key=True, index=True)
    vendor_name = Column(String, nullable=False)
    vendor_code = Column(String, nullable=True)
    address_line1 = Column(String, nullable=False)
    address_line2 = Column(String, nullable=True)
    city = Column(String, nullable=False)
    state = Column(String, nullable=False)
    pin_code = Column(String, nullable=False)
    country = Column(String, nullable=False)
    phone = Column(String, nullable=True)
    mobile = Column(String, nullable=False)
    email = Column(String, nullable=False)
    whatsapp = Column(String, nullable=True)

    statutory_id = Column(Integer, ForeignKey("statutory_details.id"), nullable=False)
    contact_person_id = Column(Integer, ForeignKey("contact_persons.id"), nullable=False)
    contract_id = Column(Integer, ForeignKey("contract_details.id"), nullable=True)

    statutory = relationship("StatutoryDetails")
    contact_person = relationship("ContactPerson")
    contract = relationship("ContractDetails")

    documents = relationship(
        "Document",
        back_populates="vendor",
        cascade="all, delete-orphan"
    )


class Document(Base):
    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, index=True)
    document_type = Column(String, nullable=False)
    document_id = Column(String, nullable=True)
    file_path = Column(String, nullable=False)
    file_type = Column(String, nullable=False)

    vendor_id = Column(Integer, ForeignKey("vendors.id"), nullable=False)
    vendor = relationship("Vendor", back_populates="documents")
  