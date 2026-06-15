#Imports
from fastapi import FastAPI, Depends, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles  
from fastapi.templating import Jinja2Templates 
from sqlalchemy.orm import Session
from database import engine, get_db
from models import Base, Clinic, Users, Service
from schemas import ClinicCreate, UsersCreate, ServiceCreate
from auth import hash_password
from auth import verify_password, create_access_token

Base.metadata.create_all(bind=engine)

# Initialize FastAPI 
app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")


# GET - Home page
@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


#clinic
#post
@app.post("/clinics")
def add_clinic(
        clinic: ClinicCreate, 
        db: Session = Depends(get_db) 
):
    new_clinic = Clinic(
        clinic_name=clinic.clinic_name,
        address=clinic.address,
        district=clinic.district,
        phone_number=clinic.phone_number
    )
    db.add(new_clinic)
    db.commit()
    db.refresh(new_clinic)

    return {"message": "Clinic added successfully", "clinic": {
        "id": new_clinic.id,
        "clinic_name": new_clinic.clinic_name,
        "address": new_clinic.address,
        "district": new_clinic.district,
        "phone_number": new_clinic.phone_number
    }}


#get
@app.get("/clinics")
def get_clinics(
        db: Session = Depends(get_db)
):
    return db.query(Clinic).all()


#get clinic id
@app.get("/clinics/{id}")
def get_clinic(
        id: int,
        db: Session = Depends(get_db)
):
    return db.query(Clinic).filter(
        Clinic.id == id
    ).first()


#put or update existing clinic
@app.put("/clinics/{id}")
def update_clinic(
        id: int,
        clinic: ClinicCreate,
        db: Session = Depends(get_db)
):
    old_clinic = db.query(Clinic).filter(
        Clinic.id == id
    ).first()
    if not old_clinic:
        return {"message": "Clinic not found"}
    old_clinic.clinic_name = clinic.clinic_name
    old_clinic.address = clinic.address
    old_clinic.district = clinic.district
    old_clinic.phone_number = clinic.phone_number
    db.commit()
    db.refresh(old_clinic)

    return {"message": "Clinic updated", "clinic": {
        "id": old_clinic.id,
        "clinic_name": old_clinic.clinic_name,
        "address": old_clinic.address,
        "district": old_clinic.district,
        "phone_number": old_clinic.phone_number
    }}


#deleteclinic
@app.delete("/clinics/{id}")
def delete_clinic(
        id: int,
        db: Session = Depends(get_db)
):
    clinic = db.query(Clinic).filter(
        Clinic.id == id
    ).first()
    if not clinic:
        return {"message": "Clinic not found"}
    db.delete(clinic)
    db.commit()

    return {"message": "Clinic deleted"}


# get Search clinics by district
@app.get("/clinics/search/{district}")
def search_clinic(
        district: str,
        db: Session = Depends(get_db)
):
    return db.query(Clinic).filter(
        Clinic.district == district
    ).all()

#user
#post
@app.post("/users")
def add_user(
        user: UsersCreate,
        db: Session = Depends(get_db)
):
    new_user = Users(
        username=user.username,
        email=user.email,
        password=hash_password(user.password),
        role=user.role or "user"
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {
        "message": "User registered",
        "user": {
            "id": new_user.id,
            "username": new_user.username,
            "email": new_user.email,
            "role": new_user.role
        }
    }


#get
@app.get("/users")
def get_users(
        db: Session = Depends(get_db)
):
    return db.query(Users).all()
# POST - Create a new service
@app.post("/services")
def add_service(
        service: ServiceCreate,
        db: Session = Depends(get_db)
):
    new_service = Service(
        service_name=service.service_name,
        description=service.description,
        clinic_id=service.clinic_id
    )
    db.add(new_service)
    db.commit()
    db.refresh(new_service)

    return {"message": "Service added successfully", "service": {
        "id": new_service.id,
        "service_name": new_service.service_name,
        "description": new_service.description,
        "clinic_id": new_service.clinic_id
    }}


# GET - Retrieve all services
@app.get("/services")
def get_services(
        db: Session = Depends(get_db)
):
    return db.query(Service).all()

# POST - User login (authenticate and return JWT token)
@app.post("/login")
def login(
        email: str,
        password: str,
        db: Session = Depends(get_db)
):
    user = db.query(Users).filter(
        Users.email == email
    ).first()
    if not user:
        return {"message": "User not found"}
    if not verify_password(password, user.password):
        return {"message": "Incorrect password"}
    token = create_access_token({"sub": user.email})

    return {
        "access_token": token,
        "token_type": "bearer"
    }