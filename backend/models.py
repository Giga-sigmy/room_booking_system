from datetime import datetime
from zoneinfo import ZoneInfo

from sqlalchemy import Boolean, Column, CheckConstraint, DateTime, Float, ForeignKey, Integer, String, UniqueConstraint
from sqlalchemy.orm import relationship

from connectors.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    password_hash = Column(String(255), nullable=False)
    role = Column(String(20), nullable=False, default="user")
    created_at = Column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(ZoneInfo("Europe/Warsaw")),
    )

    reservations = relationship("Reservation", back_populates="user")


class Room(Base):
    __tablename__ = "rooms"

    id = Column(Integer, primary_key=True)
    name = Column(String(100), unique=True, nullable=False)
    floor = Column(Integer, nullable=False)
    capacity = Column(Integer, nullable=False)
    description = Column(String(500), nullable=True)
    is_active = Column(Boolean, nullable=False, default=True)
    created_at = Column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(ZoneInfo("Europe/Warsaw")),
    )

    __table_args__ = (
        CheckConstraint("floor >= 0", name="ck_rooms_floor_nonnegative"),
        CheckConstraint("capacity > 0", name="ck_rooms_capacity_positive"),
    )

    reservations = relationship("Reservation", back_populates="room")
    locations = relationship("RoomLocation", back_populates="room", cascade="all, delete-orphan")


class Reservation(Base):
    __tablename__ = "reservations"

    id = Column(Integer, primary_key=True)
    room_id = Column(ForeignKey("rooms.id", ondelete="CASCADE"), nullable=False)
    user_id = Column(ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    status = Column(String(20), nullable=False, default="pending")
    start_time = Column(
        DateTime(timezone=True),
        nullable=False,
    )
    end_time = Column(
        DateTime(timezone=True),
        nullable=False,
    )
    created_at = Column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(ZoneInfo("Europe/Warsaw")),
    )

    __table_args__ = (
        CheckConstraint("end_time > start_time", name="ck_reservations_valid_time"),
    )

    room = relationship("Room", back_populates="reservations")
    user = relationship("User", back_populates="reservations")


class FloorPlan(Base):
    __tablename__ = "floor_plans"

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False, unique=True)
    width = Column(Float, nullable=False)
    height = Column(Float, nullable=False)

    created_at = Column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(ZoneInfo("Europe/Warsaw")),
    )

    __table_args__ = (
        CheckConstraint("width > 0 AND height > 0", name="ck_floor_plans_dimensions_positive"),
    )

    locations = relationship("RoomLocation", back_populates="floor_plan", cascade="all, delete-orphan")


class RoomLocation(Base):
    __tablename__ = "room_locations"

    id = Column(Integer, primary_key=True)
    room_id = Column(ForeignKey("rooms.id", ondelete="CASCADE"), nullable=False)
    floor_plan_id = Column(ForeignKey("floor_plans.id", ondelete="CASCADE"), nullable=False)
    x_position = Column(Float, nullable=False)
    y_position = Column(Float, nullable=False)
    width = Column(Float, nullable=False)
    height = Column(Float, nullable=False)
    created_at = Column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(ZoneInfo("Europe/Warsaw")),
    )

    __table_args__ = (
        UniqueConstraint("room_id", name="uq_room_locations_room"),
    )

    room = relationship("Room", back_populates="locations")
    floor_plan = relationship("FloorPlan", back_populates="locations")
