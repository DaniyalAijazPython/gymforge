"""
Database models for GymForge.
Uses Reflex's built-in SQLModel integration (no separate DB setup needed).
Tables are auto-created on first run via reflex db init && reflex db migrate.
"""

import datetime
from typing import Optional
import reflex as rx
import sqlmodel


# ─────────────────────────────────────────────
# MEMBERS
# ─────────────────────────────────────────────
class Member(rx.Model, table=True):
    """A registered gym member."""
    name: str
    email: str = sqlmodel.Field(unique=True, index=True)
    phone: Optional[str] = None
    plan: str = "starter"          # starter | forge | elite
    status: str = "active"         # active | inactive | cancelled
    goals: Optional[str] = None
    joined_at: datetime.datetime = sqlmodel.Field(
        default_factory=datetime.datetime.utcnow
    )
    last_checkin: Optional[datetime.datetime] = None


# ─────────────────────────────────────────────
# CONTACT FORM SUBMISSIONS
# ─────────────────────────────────────────────
class ContactSubmission(rx.Model, table=True):
    """Message sent via the website contact form."""
    name: str
    email: str
    message: Optional[str] = None
    status: str = "new"            # new | read | replied
    submitted_at: datetime.datetime = sqlmodel.Field(
        default_factory=datetime.datetime.utcnow
    )


# ─────────────────────────────────────────────
# CLASS BOOKINGS
# ─────────────────────────────────────────────
class ClassBooking(rx.Model, table=True):
    """A member booking a class or PT session."""
    member_id: Optional[int] = sqlmodel.Field(default=None, foreign_key="member.id")
    member_name: str
    member_email: str
    class_type: str                # e.g. "HIIT", "Strength", "Combat", "Mobility"
    trainer: str
    scheduled_at: datetime.datetime
    status: str = "confirmed"      # confirmed | cancelled | completed
    notes: Optional[str] = None
    booked_at: datetime.datetime = sqlmodel.Field(
        default_factory=datetime.datetime.utcnow
    )


# ─────────────────────────────────────────────
# MEMBERSHIP PLANS (reference table)
# ─────────────────────────────────────────────
class Plan(rx.Model, table=True):
    """Membership plan definition (editable from admin)."""
    name: str = sqlmodel.Field(unique=True)   # starter | forge | elite
    display_name: str
    price_monthly: float
    features: str                  # JSON string list
    is_active: bool = True


# ─────────────────────────────────────────────
# CHECK-INS
# ─────────────────────────────────────────────
class CheckIn(rx.Model, table=True):
    """Daily gym check-in log."""
    member_id: int = sqlmodel.Field(foreign_key="member.id")
    member_name: str
    checked_in_at: datetime.datetime = sqlmodel.Field(
        default_factory=datetime.datetime.utcnow
    )
