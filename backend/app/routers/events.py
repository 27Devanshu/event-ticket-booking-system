from datetime import datetime, timezone
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import Event, User
from ..schemas import EventCreate, EventUpdate, EventResponse
from ..auth import get_current_user, require_admin

router = APIRouter(prefix="/api/events", tags=["Events"])


def to_naive_utc(dt: datetime) -> datetime:
    if dt.tzinfo is not None:
        return dt.astimezone(timezone.utc).replace(tzinfo=None)
    return dt


@router.post("", response_model=EventResponse, status_code=status.HTTP_201_CREATED)
def create_event(
    event_data: EventCreate,
    db: Session = Depends(get_db),
    _: User = Depends(require_admin),
):
    existing = db.query(Event).filter(Event.event_code == event_data.event_code).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Event code '{event_data.event_code}' already exists",
        )

    new_event = Event(
        event_code=event_data.event_code,
        name=event_data.name,
        venue=event_data.venue,
        category=event_data.category,
        date_time=to_naive_utc(event_data.date_time),
        ticket_price=event_data.ticket_price,
        seats_available=event_data.seats_available,
    )
    db.add(new_event)
    db.commit()
    db.refresh(new_event)
    return new_event


@router.get("", response_model=List[EventResponse])
def list_upcoming_events(
    db: Session = Depends(get_db),
    _: User = Depends(get_current_user),
):
    now = datetime.now(timezone.utc).replace(tzinfo=None)
    return (
        db.query(Event)
        .filter(Event.date_time > now)
        .order_by(Event.date_time.asc())
        .all()
    )


@router.get("/search", response_model=List[EventResponse])
def search_events(
    name: Optional[str] = Query(None),
    venue: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    start_date: Optional[datetime] = Query(None),
    end_date: Optional[datetime] = Query(None),
    min_price: Optional[float] = Query(None, ge=0),
    max_price: Optional[float] = Query(None, ge=0),
    db: Session = Depends(get_db),
    _: User = Depends(get_current_user),
):
    query = db.query(Event)

    if name:
        query = query.filter(Event.name.ilike(f"%{name}%"))
    if venue:
        query = query.filter(Event.venue.ilike(f"%{venue}%"))
    if category:
        query = query.filter(Event.category.ilike(f"%{category}%"))
    if start_date:
        query = query.filter(Event.date_time >= to_naive_utc(start_date))
    if end_date:
        query = query.filter(Event.date_time <= to_naive_utc(end_date))
    if min_price is not None:
        query = query.filter(Event.ticket_price >= min_price)
    if max_price is not None:
        query = query.filter(Event.ticket_price <= max_price)

    return query.order_by(Event.date_time.asc()).all()


@router.put("/{event_id}", response_model=EventResponse)
def update_event(
    event_id: int,
    event_data: EventUpdate,
    db: Session = Depends(get_db),
    _: User = Depends(require_admin),
):
    event = db.query(Event).filter(Event.id == event_id).first()
    if not event:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Event not found")

    update_fields = event_data.model_dump(exclude_unset=True)

    if "event_code" in update_fields and update_fields["event_code"] != event.event_code:
        duplicate = (
            db.query(Event)
            .filter(Event.event_code == update_fields["event_code"])
            .first()
        )
        if duplicate:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Event code '{update_fields['event_code']}' already exists",
            )

    if "date_time" in update_fields and update_fields["date_time"] is not None:
        update_fields["date_time"] = to_naive_utc(update_fields["date_time"])

    for key, value in update_fields.items():
        setattr(event, key, value)

    db.commit()
    db.refresh(event)
    return event


@router.delete("/{event_id}")
def delete_event(
    event_id: int,
    db: Session = Depends(get_db),
    _: User = Depends(require_admin),
):
    event = db.query(Event).filter(Event.id == event_id).first()
    if not event:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Event not found")

    db.delete(event)
    db.commit()
    return {"detail": "Event deleted successfully"}