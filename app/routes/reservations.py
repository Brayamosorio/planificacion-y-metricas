from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models.reservation import Reservation
from app.models.room import Room
from app.schemas import ReservationCreate, Reservation as ReservationSchema
from app.routes.auth import oauth2_scheme
from datetime import datetime

router = APIRouter()

@router.post("/reservations/", response_model=ReservationSchema)
def create_reservation(
    reservation: ReservationCreate,
    db: Session = Depends(get_db),
    token: str = Depends(oauth2_scheme)
):
    # Check room availability
    room = db.query(Room).filter(Room.id == reservation.room_id).first()
    if not room:
        raise HTTPException(status_code=404, detail="Room not found")
    
    # Calculate total price
    days = (reservation.check_out_date - reservation.check_in_date).days
    total_price = days * room.price_per_night
    
    # Create reservation
    db_reservation = Reservation(
        user_id=1,  # TODO: Get from token
        room_id=reservation.room_id,
        check_in_date=reservation.check_in_date,
        check_out_date=reservation.check_out_date,
        total_price=total_price,
        status="pending",
        payment_status="pending"
    )
    
    db.add(db_reservation)
    db.commit()
    db.refresh(db_reservation)
    return db_reservation

@router.post("/reservations/{reservation_id}/pay")
def process_payment(
    reservation_id: int,
    db: Session = Depends(get_db),
    token: str = Depends(oauth2_scheme)
):
    reservation = db.query(Reservation).filter(Reservation.id == reservation_id).first()
    if not reservation:
        raise HTTPException(status_code=404, detail="Reservation not found")
    
    # Simulate payment processing
    reservation.payment_status = "completed"
    reservation.status = "confirmed"
    
    db.commit()
    return {"message": "Payment processed successfully"}