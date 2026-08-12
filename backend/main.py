from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware

from database import engine, SessionLocal
from models import Base
import crud

from schemas import (
    PlaceCreate,
    PlaceResponse,
    GuideResponse,
    BookingCreate,
    BookingResponse,
    UserCreate,
    UserResponse,
    LoginRequest,
    LoginResponse
)


# =====================================================
# CREATE DATABASE TABLES
# =====================================================

Base.metadata.create_all(bind=engine)


# =====================================================
# FASTAPI APP
# =====================================================

app = FastAPI(
    title="DiscoverX Sylhet API"
)


# =====================================================
# CORS
# =====================================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# =====================================================
# DATABASE CONNECTION
# =====================================================

def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


# =====================================================
# HOME
# =====================================================

@app.get("/")
def home():

    return {
        "message": "DiscoverX Backend Running"
    }


# =====================================================
# PLACES
# =====================================================

@app.get(
    "/places",
    response_model=list[PlaceResponse]
)
def read_places(
    db: Session = Depends(get_db)
):

    return crud.get_places(db)


@app.post(
    "/places",
    response_model=PlaceResponse
)
def add_place(
    place: PlaceCreate,
    db: Session = Depends(get_db)
):

    return crud.create_place(
        db,
        place
    )


# =====================================================
# GUIDES
# =====================================================

@app.get(
    "/guides",
    response_model=list[GuideResponse]
)
def read_guides(
    db: Session = Depends(get_db)
):

    return crud.get_guides(db)


# =====================================================
# BOOKINGS
# =====================================================

@app.post(
    "/bookings",
    response_model=BookingResponse
)
def create_new_booking(
    booking: BookingCreate,
    db: Session = Depends(get_db)
):

    return crud.create_booking(
        db,
        booking
    )


# =====================================================
# USER SIGN UP
# =====================================================

@app.post(
    "/signup",
    response_model=UserResponse
)
def signup(
    user: UserCreate,
    db: Session = Depends(get_db)
):

    # Check whether email already exists
    existing_user = crud.get_user_by_email(
        db,
        user.email
    )

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    return crud.create_user(
        db,
        user
    )


# =====================================================
# USER SIGN IN
# =====================================================

@app.post(
    "/signin",
    response_model=LoginResponse
)
def signin(
    login_data: LoginRequest,
    db: Session = Depends(get_db)
):

    return crud.login_user(
        db,
        login_data
    )