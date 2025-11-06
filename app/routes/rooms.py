from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from datetime import date
from app.database import get_db
from app.models.room import Room
from app.models.reservation import Reservation
from app.schemas import RoomCreate, Room as RoomSchema, RoomSearch

router = APIRouter()

@router.post("/rooms/", response_model=RoomSchema)
def create_room(room: RoomCreate, db: Session = Depends(get_db)):
    db_room = Room(**room.dict())
    db.add(db_room)
    db.commit()
    db.refresh(db_room)
    return db_room

@router.get("/rooms/", response_model=List[RoomSchema])
def search_rooms(
    search: RoomSearch,
    db: Session = Depends(get_db)
):
    query = db.query(Room).filter(Room.is_available == True)
    
    # Apply filters
    if search.room_type:
        query = query.filter(Room.room_type == search.room_type)
    if search.min_price:
        query = query.filter(Room.price_per_night >= search.min_price)
    if search.max_price:
        query = query.filter(Room.price_per_night <= search.max_price)
    if search.capacity:
        query = query.filter(Room.capacity >= search.capacity)
    
    # Check availability for the given dates
    reserved_rooms = db.query(Reservation.room_id).filter(
        Reservation.check_in_date <= search.check_out,
        Reservation.check_out_date >= search.check_in,
        Reservation.status != "cancelled"
    ).all()
    
    reserved_room_ids = [room[0] for room in reserved_rooms]
    query = query.filter(Room.id.notin_(reserved_room_ids))
    
    return query.all()

@router.get("/rooms/{room_id}", response_model=RoomSchema)
def get_room(room_id: int, db: Session = Depends(get_db)):
    room = db.query(Room).filter(Room.id == room_id).first()
    if room is None:
        raise HTTPException(status_code=404, detail="Room not found")
    return room