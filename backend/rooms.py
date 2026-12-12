from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, ConfigDict, Field, model_validator
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from connectors.database import get_db
from models import Room

router = APIRouter(prefix="/rooms", tags=["rooms"])

class RoomCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    floor: int = Field(ge=0)
    capacity: int = Field(gt=0)
    description: str | None = Field(default=None, max_length=500)
    is_active: bool = True


class RoomResponse(RoomCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int


class RoomUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=100)
    floor: int | None = Field(default=None, ge=0)
    capacity: int | None = Field(default=None, gt=0)
    description: str | None = Field(default=None, max_length=500)
    is_active: bool | None = None

    @model_validator(mode="after")
    def validate_patch(self):
        if not self.model_fields_set:
            raise ValueError("At least one field must be provided")

        for field in ("name", "floor", "capacity", "is_active"):
            if field in self.model_fields_set and getattr(self, field) is None:
                raise ValueError(f"{field} cannot be null")
        return self


@router.get("", response_model=list[RoomResponse])
def get_rooms(db: Session = Depends(get_db)):
    return db.scalars(select(Room).order_by(Room.floor, Room.name)).all()


@router.post("", response_model=RoomResponse, status_code=status.HTTP_201_CREATED)
def create_room(payload: RoomCreate, db: Session = Depends(get_db)):
    room = Room(**payload.model_dump())
    db.add(room)
    try:
        db.commit()
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status_code=409, detail="A room with this name already exists.") from exc
    db.refresh(room)
    return room


@router.get("/{room_id}", response_model=RoomResponse)
def get_room(room_id: int, db: Session = Depends(get_db)):
    room = db.get(Room, room_id)
    if room is None:
        raise HTTPException(status_code=404, detail="Room does not exist.")
    return room


@router.delete("/{room_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_room(room_id: int, db: Session = Depends(get_db)):
    room = db.get(Room, room_id)
    if room is None:
        raise HTTPException(status_code=404, detail="Room does not exist.")
    db.delete(room)
    db.commit()


@router.patch("/{room_id}", response_model=RoomResponse, status_code=status.HTTP_200_OK)
def update_room(room_id: int, payload: RoomUpdate, db: Session = Depends(get_db)):
    room = db.get(Room, room_id)
    if room is None:
        raise HTTPException(status_code=404, detail="Room does not exist.")

    for key, value in payload.model_dump(exclude_unset=True).items():
        setattr(room, key, value)
    try:
        db.commit()
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status_code=409, detail="The room update conflicts with existing data.") from exc
    db.refresh(room)
    return room





