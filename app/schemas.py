from pydantic import BaseModel, EmailStr
from datetime import date
from typing import Optional

# User schemas
class UserBase(BaseModel):
    email: EmailStr
    username: str

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: int
    is_active: bool

    class Config:
        orm_mode = True

# Room schemas
class RoomBase(BaseModel):
    room_number: str
    room_type: str
    price_per_night: float
    capacity: int
    description: str

class RoomCreate(RoomBase):
    pass

class Room(RoomBase):
    id: int
    is_available: bool

    class Config:
        orm_mode = True

# Reservation schemas
class ReservationBase(BaseModel):
    check_in_date: date
    check_out_date: date

class ReservationCreate(ReservationBase):
    room_id: int

class Reservation(ReservationBase):
    id: int
    user_id: int
    room_id: int
    total_price: float
    status: str
    payment_status: str

    class Config:
        orm_mode = True

# Search schema
class RoomSearch(BaseModel):
    check_in: date
    check_out: date
    room_type: Optional[str] = None
    min_price: Optional[float] = None
    max_price: Optional[float] = None
    capacity: Optional[int] = None