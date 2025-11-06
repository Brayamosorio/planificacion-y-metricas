from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine, Base
from app.routes import auth, rooms, reservations

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Hotel Reservation System")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router, tags=["authentication"])
app.include_router(rooms.router, tags=["rooms"])
app.include_router(reservations.router, tags=["reservations"])

@app.get("/")
async def root():
    return {"message": "Hotel Reservation System API"}