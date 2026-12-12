from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, selectinload

from connectors.database import get_db
from models import FloorPlan, Room, RoomLocation

router = APIRouter(prefix="/floor-plans", tags=["floor plans"])


class FloorPlanCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    width: float = Field(gt=0)
    height: float = Field(gt=0)


class RoomSummary(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    capacity: int
    is_active: bool


class RoomLocationCreate(BaseModel):
    room_id: int = Field(gt=0)
    x_position: float = Field(ge=0)
    y_position: float = Field(ge=0)
    width: float = Field(gt=0)
    height: float = Field(gt=0)


class RoomLocationResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    room_id: int
    floor_plan_id: int
    x_position: float
    y_position: float
    width: float
    height: float
    room: RoomSummary


class FloorPlanResponse(FloorPlanCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int
    locations: list[RoomLocationResponse] = Field(default_factory=list)


@router.get("", response_model=list[FloorPlanResponse])
def list_floor_plans(db: Session = Depends(get_db)):
    statement = select(FloorPlan).options(
        selectinload(FloorPlan.locations).selectinload(RoomLocation.room)
    ).order_by(FloorPlan.name)
    return db.scalars(statement).all()


@router.post("", response_model=FloorPlanResponse, status_code=status.HTTP_201_CREATED)
def create_floor_plan(payload: FloorPlanCreate, db: Session = Depends(get_db)):
    floor_plan = FloorPlan(**payload.model_dump())
    db.add(floor_plan)
    try:
        db.commit()
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status_code=409, detail="A floor plan with this name already exists.") from exc
    db.refresh(floor_plan)
    return floor_plan


@router.post("/{floor_plan_id}/locations", response_model=RoomLocationResponse, status_code=status.HTTP_201_CREATED)
def create_room_location(
    floor_plan_id: int,
    payload: RoomLocationCreate,
    db: Session = Depends(get_db),
):
    floor_plan = db.get(FloorPlan, floor_plan_id)
    if floor_plan is None:
        raise HTTPException(status_code=404, detail="Floor plan does not exist.")

    room = db.get(Room, payload.room_id)
    if room is None:
        raise HTTPException(status_code=404, detail="Room does not exist.")
    if payload.x_position + payload.width > floor_plan.width or payload.y_position + payload.height > floor_plan.height:
        raise HTTPException(status_code=422, detail="The room location is outside the floor plan boundaries.")

    location = RoomLocation(floor_plan_id=floor_plan_id, **payload.model_dump())
    db.add(location)
    try:
        db.commit()
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status_code=409, detail="This room already has a location assigned.") from exc
    db.refresh(location)
    return location
