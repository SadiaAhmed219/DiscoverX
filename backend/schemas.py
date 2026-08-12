from pydantic import BaseModel
from datetime import datetime


# =====================================================
# PLACE SCHEMA
# =====================================================

class PlaceBase(BaseModel):

    name: str
    location: str
    cost: float
    rating: float
    image: str


class PlaceCreate(PlaceBase):
    pass


class PlaceResponse(PlaceBase):

    id: int

    class Config:
        from_attributes = True


# =====================================================
# GUIDE SCHEMA
# =====================================================

class GuideBase(BaseModel):

    name: str
    phone: str
    rating: float


class GuideResponse(GuideBase):

    id: int

    class Config:
        from_attributes = True


# =====================================================
# BOOKING SCHEMA
# =====================================================

class BookingCreate(BaseModel):

    tourist_name: str
    phone: str

    place_id: int

    day: str
    time: str

    duration: str

    guide_id: int

    payment_method: str

    transaction_number: str

    total_cost: float


class BookingResponse(BaseModel):

    id: int

    tourist_name: str
    phone: str

    place_id: int

    day: str
    time: str

    duration: str

    guide_id: int

    payment_method: str

    transaction_number: str

    total_cost: float

    created_at: datetime

    class Config:
        from_attributes = True


# =====================================================
# USER SIGN UP SCHEMA
# =====================================================

class UserCreate(BaseModel):

    full_name: str
    email: str
    password: str


# =====================================================
# USER RESPONSE SCHEMA
# =====================================================

class UserResponse(BaseModel):

    id: int
    full_name: str
    email: str
    role: str

    class Config:
        from_attributes = True


# =====================================================
# USER SIGN IN SCHEMA
# =====================================================

class LoginRequest(BaseModel):

    email: str
    password: str


# =====================================================
# LOGIN RESPONSE SCHEMA
# =====================================================

class LoginResponse(BaseModel):

    message: str
    role: str
    full_name: str
    email: str