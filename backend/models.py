from sqlalchemy import Column, Integer, String, Float, DateTime
from datetime import datetime
from database import Base


# =====================================================
# PLACE MODEL
# =====================================================

class Place(Base):

    __tablename__ = "places"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    name = Column(
        String(100)
    )

    location = Column(
        String(200)
    )

    cost = Column(
        Float
    )

    rating = Column(
        Float
    )

    image = Column(
        String(200)
    )


# =====================================================
# GUIDE MODEL
# =====================================================

class Guide(Base):

    __tablename__ = "guides"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    name = Column(
        String(100)
    )

    phone = Column(
        String(20)
    )

    rating = Column(
        Float
    )


# =====================================================
# BOOKING MODEL
# =====================================================

class Booking(Base):

    __tablename__ = "bookings"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    tourist_name = Column(
        String(100)
    )

    phone = Column(
        String(20)
    )

    place_id = Column(
        Integer
    )

    day = Column(
        String(20)
    )

    time = Column(
        String(100)
    )

    duration = Column(
        String(50)
    )

    guide_id = Column(
        Integer
    )

    payment_method = Column(
        String(50)
    )

    transaction_number = Column(
        String(100)
    )

    total_cost = Column(
        Float
    )

    created_at = Column(
        DateTime,
        default=datetime.now
    )


# =====================================================
# USER MODEL
# =====================================================

class User(Base):

    __tablename__ = "users"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    full_name = Column(
        String(100),
        nullable=False
    )

    email = Column(
        String(150),
        unique=True,
        index=True,
        nullable=False
    )

    password = Column(
        String(255),
        nullable=False
    )

    role = Column(
        String(20),
        default="user",
        nullable=False
    )