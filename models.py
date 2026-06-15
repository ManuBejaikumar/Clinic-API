from sqlalchemy import Column, Integer, String, ForeignKey
from database import Base


class Clinic(Base):
    __tablename__ = "clinics"

    id = Column(Integer, primary_key=True)
    clinic_name = Column(String)
    address = Column(String)
    district = Column(String)
    phone_number = Column(String)


class Users(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    username = Column(String)
    email = Column(String)
    password = Column(String)
    role = Column(String)


class Service(Base):
    __tablename__ = "services"

    id = Column(Integer, primary_key=True)
    service_name = Column(String)
    description = Column(String)
    clinic_id = Column(Integer, ForeignKey("clinics.id"))