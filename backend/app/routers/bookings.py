from datetime import datetime, timezone
from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session, joinedload

from ..database import get_db
from ..models import Event, Booking, User
from ..schemas import BookingCreate, BookingResponse, AddSeatsRequest, EventResponse
from ..auth import get_current_user, require_admin

router = APIRouter(prefix="/api", tags=["Bookings"])


@router.post("/events/{event_id}/book", response_model=BookingResponse, status_code=status.HTTP_201_CREATED)
def book_tickets(
    event_id: int,
    booking_data: BookingCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    event = db.query(Event).filter(Event.id == event_id).first()
    if not event:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Event not found")

    now = datetime.now(timezone.utc).replace(tzinfo=None)
    if event.date_time <= now:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cannot book tickets for a past or already started event",
        )

    if booking_data.tickets > event.seats_available:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Only {event.seats_available} seats available",
        )

    event.seats_available -= booking_data.tickets
    total_price = event.ticket_price * booking_data.tickets

    new_booking = Booking(
        user_id=current_user.id,
        event_id=event.id,
        tickets=booking_data.tickets,
        total_price=total_price,
        status="confirmed",
    )
    db.add(new_booking)
    db.commit()
    db.refresh(new_booking)
    return new_booking


@router.post("/events/{event_id}/add-seats", response_model=EventResponse)
def add_seats(
    event_id: int,
    data: AddSeatsRequest,
    db: Session = Depends(get_db),
    _: User = Depends(require_admin),
):
    event = db.query(Event).filter(Event.id == event_id).first()
    if not event:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Event not found")

    event.seats_available += data.seats
    db.commit()
    db.refresh(event)
    return event


@router.get("/bookings/me", response_model=List[BookingResponse])
def get_my_bookings(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return (
        db.query(Booking)
        .options(joinedload(Booking.event))
        .filter(Booking.user_id == current_user.id)
        .order_by(Booking.booked_at.desc())
        .all()
    )


@router.post("/bookings/{booking_id}/cancel", response_model=BookingResponse)
def cancel_booking(
    booking_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    booking = (
        db.query(Booking)
        .options(joinedload(Booking.event))
        .filter(Booking.id == booking_id)
        .first()
    )
    if not booking:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Booking not found")

    if booking.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You can only cancel your own bookings",
        )

    if booking.status == "cancelled":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Booking is already cancelled",
        )

    now = datetime.now(timezone.utc).replace(tzinfo=None)
    if booking.event.date_time <= now:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cannot cancel a booking after the event has started",
        )

    booking.status = "cancelled"
    booking.event.seats_available += booking.tickets
    db.commit()
    db.refresh(booking)
    return booking