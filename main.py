from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from database import engine, SessionLocal
import models
import schemas

import requests

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="ResQHub API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def home():
    return {"message": "ResQHub backend running"}


# CONTACTS
@app.post("/contacts")
def create_contact(contact: schemas.ContactCreate, db: Session = Depends(get_db)):
    new_contact = models.EmergencyContact(**contact.dict())
    db.add(new_contact)
    db.commit()
    db.refresh(new_contact)
    return new_contact


@app.get("/contacts")
def get_contacts(db: Session = Depends(get_db)):
    return db.query(models.EmergencyContact).all()


# EMERGENCY PROFILE
@app.post("/profile")
def create_profile(profile: schemas.ProfileCreate, db: Session = Depends(get_db)):
    new_profile = models.EmergencyProfile(**profile.dict())
    db.add(new_profile)
    db.commit()
    db.refresh(new_profile)
    return new_profile


# SOS ALERT
@app.post("/sos")
def send_sos(sos: schemas.SOSRequest, db: Session = Depends(get_db)):
    sos_log = models.SOSLog(**sos.dict())
    db.add(sos_log)
    db.commit()

    contacts = db.query(models.EmergencyContact).all()

    return {
        "status": "SOS triggered",
        "location": {
            "lat": sos.latitude,
            "lng": sos.longitude
        },
        "contacts_count": len(contacts)
    }


# NEARBY HOSPITALS
@app.get("/hospitals")
def get_nearby_hospitals(lat: float, lng: float):

    overpass_url = "https://overpass-api.de/api/interpreter"

    query = f"""
    [out:json];
    node
      [amenity=hospital]
      (around:5000,{lat},{lng});
    out;
    """

    response = requests.get(overpass_url, params={"data": query})

    if response.status_code != 200:
        return {"error": "Unable to fetch hospitals"}

    data = response.json()

    hospitals = []

    for element in data["elements"]:
        hospitals.append({
            "name": element["tags"].get("name", "Unknown Hospital"),
            "lat": element["lat"],
            "lng": element["lon"]
        })

    return hospitals


# FIRST AID GUIDES
@app.post("/guides")
def create_guide(title: str, description: str, steps: str, db: Session = Depends(get_db)):
    guide = models.FirstAidGuide(
        title=title,
        description=description,
        steps=steps
    )
    db.add(guide)
    db.commit()
    db.refresh(guide)
    return guide


@app.get("/guides")
def get_guides(db: Session = Depends(get_db)):
    return db.query(models.FirstAidGuide).all()