from datetime import datetime
from typing import Optional
from pydantic import BaseModel, EmailStr, Field


class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(..., min_length=6)
    role: str = "user"  # "user" or "admin"


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    id: int
    email: EmailStr
    role: str

    model_config = {"from_attributes": True}


class Token(BaseModel):
    access_token: str
    token_type: str
    role: str
    email: EmailStr


class EventCreate(BaseModel):
    event_code: str = Field(..., min_length=1)
    name: str = Field(..., min_length=1)
    venue: str = Field(..., min_length=1)
    category: str = Field(..., min_length=1)
    date_time: datetime
    ticket_price: float = Field(..., ge=0)
    seats_available: int = Field(..., ge=0)


class EventUpdate(BaseModel):
    event_code: Optional[str] = Field(None, min_length=1)
    name: Optional[str] = Field(None, min_length=1)
    venue: Optional[str] = Field(None, min_length=1)
    category: Optional[str] = Field(None, min_length=1)
    date_time: Optional[datetime] = None
    ticket_price: Optional[float] = Field(None, ge=0)
    seats_available: Optional[int] = Field(None, ge=0)


class EventResponse(BaseModel):
    id: int
    event_code: str
    name: str
    venue: str
    category: str
    date_time: datetime
    ticket_price: float
    seats_available: int

    model_config = {"from_attributes": True}
    
class BookingCreate(BaseModel):
    tickets: int = Field(..., ge=1)


class AddSeatsRequest(BaseModel):
    seats: int = Field(..., ge=1)


class BookingResponse(BaseModel):
    id: int
    user_id: int
    event_id: int
    tickets: int
    total_price: float
    booked_at: datetime
    status: str
    event: Optional[EventResponse] = None

    model_config = {"from_attributes": True}