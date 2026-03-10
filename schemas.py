from pydantic import BaseModel


class ContactCreate(BaseModel):
    name: str
    phone: str
    relation: str


class SOSRequest(BaseModel):
    name: str
    message: str
    latitude: float
    longitude: float


class ProfileCreate(BaseModel):
    full_name: str
    age: int
    blood_group: str
    medical_conditions: str