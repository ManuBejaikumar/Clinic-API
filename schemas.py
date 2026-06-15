from typing import Optional
from pydantic import BaseModel, EmailStr


class ClinicCreate(BaseModel):
    clinic_name: str
    address: str
    district: str
    phone_number: str


class UsersCreate(BaseModel):
    username: str
    email: EmailStr
    password: str
    role: Optional[str] = "user"


class ServiceCreate(BaseModel):
    service_name: str
    description: str
    clinic_id: int