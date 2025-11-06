"""
Script para crear y poblar la base de datos SQLite de ejemplo: hotel_reservas.db
Ejecutar:
C:/Users/USER/AppData/Local/Microsoft/WindowsApps/python3.11.exe scripts/create_db.py
"""
from sqlalchemy import create_engine, Column, Integer, String, Float, Boolean, Date, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from datetime import date, timedelta
import os

BASE_PATH = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_PATH, 'hotel_reservas.db')

engine = create_engine(f'sqlite:///{DB_PATH}', connect_args={"check_same_thread": False})
Session = sessionmaker(bind=engine)
Base = declarative_base()

class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    email = Column(String, unique=True)
    username = Column(String, unique=True)
    hashed_password = Column(String)
    is_active = Column(Boolean, default=True)

class Room(Base):
    __tablename__ = 'rooms'
    id = Column(Integer, primary_key=True)
    room_number = Column(String, unique=True)
    room_type = Column(String)
    price_per_night = Column(Float)
    is_available = Column(Boolean, default=True)
    capacity = Column(Integer)
    description = Column(String)

class Reservation(Base):
    __tablename__ = 'reservations'
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'))
    room_id = Column(Integer, ForeignKey('rooms.id'))
    check_in_date = Column(Date)
    check_out_date = Column(Date)
    total_price = Column(Float)
    status = Column(String)
    payment_status = Column(String)

    user = relationship('User')
    room = relationship('Room')


def seed():
    Base.metadata.create_all(bind=engine)
    session = Session()

    # Usuarios de ejemplo
    if session.query(User).count() == 0:
        users = [
            User(email='alice@example.com', username='alice', hashed_password='hash1'),
            User(email='bob@example.com', username='bob', hashed_password='hash2')
        ]
        session.add_all(users)
        session.commit()

    # Habitaciones de ejemplo
    if session.query(Room).count() == 0:
        rooms = [
            Room(room_number='101', room_type='simple', price_per_night=50.0, capacity=1, description='Single room'),
            Room(room_number='102', room_type='doble', price_per_night=80.0, capacity=2, description='Double room'),
            Room(room_number='201', room_type='suite', price_per_night=150.0, capacity=4, description='Suite')
        ]
        session.add_all(rooms)
        session.commit()

    # Reservas de ejemplo
    if session.query(Reservation).count() == 0:
        today = date.today()
        res = Reservation(
            user_id=1,
            room_id=1,
            check_in_date=today + timedelta(days=2),
            check_out_date=today + timedelta(days=5),
            total_price=3 * 50.0,
            status='confirmed',
            payment_status='completed'
        )
        session.add(res)
        session.commit()

    session.close()
    print(f'Base de datos creada y poblada en: {DB_PATH}')

if __name__ == '__main__':
    seed()
