from sqlalchemy import Column, Integer, String, Float, Boolean
from app.database import Base

class Room(Base):
    __tablename__ = "rooms"

    id = Column(Integer, primary_key=True, index=True)
    room_number = Column(String, unique=True, index=True)
    room_type = Column(String)  # simple, doble, suite
    price_per_night = Column(Float)
    is_available = Column(Boolean, default=True)
    capacity = Column(Integer)
    description = Column(String)