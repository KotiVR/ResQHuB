from pydantic import BaseModel

class ProfileCreate(BaseModel):

    full_name: str
    age: int
    gender: str
    address: str
    city_state: str

    blood_group: str
    phone_number: str

    guardian_name: str
    emergency_contact_1: str
    emergency_contact_2: str
    emergency_relationship: str

    medical_conditions: str
    allergies: str
    current_medications: str
    disability_info: str

    doctor_name: str
    doctor_contact: str

    preferred_hospital: str
    insurance_info: str

    organ_donor: bool