from sqlalchemy import Column, Integer, String, Text, Float, Boolean
from database import Base

class EmergencyContact(Base):
    __tablename__ = "contacts"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    phone = Column(String)
    relation = Column(String)


class FirstAidGuide(Base):
    __tablename__ = "guides"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    description = Column(Text)
    steps = Column(Text)


class EmergencyProfile(Base):
    __tablename__ = "emergency_profiles"

    id = Column(Integer, primary_key=True, index=True)

    full_name = Column(String)
    age = Column(Integer)
    gender = Column(String)
    address = Column(String)
    city_state = Column(String)

    blood_group = Column(String)
    phone_number = Column(String)

    guardian_name = Column(String)
    emergency_contact_1 = Column(String)
    emergency_contact_2 = Column(String)
    emergency_relationship = Column(String)

    medical_conditions = Column(Text)
    allergies = Column(Text)
    current_medications = Column(Text)
    disability_info = Column(Text)

    doctor_name = Column(String)
    doctor_contact = Column(String)

    preferred_hospital = Column(String)
    insurance_info = Column(String)

    organ_donor = Column(Boolean)


class SOSLog(Base):
    __tablename__ = "sos_logs"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String)
    message = Column(Text)

    latitude = Column(Float)
    longitude = Column(Float)