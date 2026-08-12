from sqlalchemy.orm import Session

from models import Place, Guide, Booking, User
from schemas import PlaceCreate, UserCreate


# =========================
# PLACE
# =========================

def get_places(db: Session):
    return db.query(Place).all()


def create_place(
    db: Session,
    place: PlaceCreate
):
    new_place = Place(
        name=place.name,
        location=place.location,
        cost=place.cost,
        rating=place.rating,
        image=place.image
    )

    db.add(new_place)
    db.commit()
    db.refresh(new_place)

    return new_place


# =========================
# GUIDE
# =========================

def get_guides(db: Session):
    return db.query(Guide).all()


# =========================
# BOOKING
# =========================

def create_booking(
    db: Session,
    booking
):
    db_booking = Booking(
        tourist_name=booking.tourist_name,
        phone=booking.phone,
        place_id=booking.place_id,
        day=booking.day,
        time=booking.time,
        duration=booking.duration,
        guide_id=booking.guide_id,
        payment_method=booking.payment_method,
        transaction_number=booking.transaction_number,
        total_cost=booking.total_cost
    )

    db.add(db_booking)
    db.commit()
    db.refresh(db_booking)

    return db_booking


# =========================
# USER SIGNUP
# =========================

def create_user(
    db: Session,
    user: UserCreate
):
    new_user = User(
    full_name=user.full_name,
    email=user.email,
    password=user.password,
    role="user"
)

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


# =========================
# FIND USER BY EMAIL
# =========================

def get_user_by_email(
    db: Session,
    email: str
):
    return db.query(User).filter(
        User.email == email
    ).first()