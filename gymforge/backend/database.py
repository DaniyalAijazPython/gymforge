"""
Database CRUD helpers.
All functions use Reflex's rx.session() context manager which
handles connection pooling and transactions automatically.
"""

import datetime
from typing import Optional
import reflex as rx

from gymforge.backend.models import (
    Member,
    ContactSubmission,
    ClassBooking,
    CheckIn,
    Plan,
)


# ─────────────────────────────────────────────
# CONTACT SUBMISSIONS
# ─────────────────────────────────────────────
def save_contact(name: str, email: str, message: str) -> ContactSubmission:
    with rx.session() as session:
        sub = ContactSubmission(name=name, email=email, message=message)
        session.add(sub)
        session.commit()
        session.refresh(sub)
        return sub


def get_all_contacts(status: Optional[str] = None) -> list[ContactSubmission]:
    with rx.session() as session:
        query = session.query(ContactSubmission)
        if status:
            query = query.filter(ContactSubmission.status == status)
        return query.order_by(ContactSubmission.submitted_at.desc()).all()


def mark_contact_read(contact_id: int):
    with rx.session() as session:
        sub = session.get(ContactSubmission, contact_id)
        if sub:
            sub.status = "read"
            session.add(sub)
            session.commit()


# ─────────────────────────────────────────────
# MEMBERS
# ─────────────────────────────────────────────
def create_member(
    name: str,
    email: str,
    plan: str = "starter",
    phone: str = "",
    goals: str = "",
) -> Member:
    with rx.session() as session:
        member = Member(
            name=name,
            email=email,
            plan=plan,
            phone=phone or None,
            goals=goals or None,
        )
        session.add(member)
        session.commit()
        session.refresh(member)
        return member


def get_all_members(status: Optional[str] = None) -> list[Member]:
    with rx.session() as session:
        query = session.query(Member)
        if status:
            query = query.filter(Member.status == status)
        return query.order_by(Member.joined_at.desc()).all()


def get_member_by_email(email: str) -> Optional[Member]:
    with rx.session() as session:
        return session.query(Member).filter(Member.email == email).first()


def update_member_plan(member_id: int, new_plan: str):
    with rx.session() as session:
        member = session.get(Member, member_id)
        if member:
            member.plan = new_plan
            session.add(member)
            session.commit()


def deactivate_member(member_id: int):
    with rx.session() as session:
        member = session.get(Member, member_id)
        if member:
            member.status = "cancelled"
            session.add(member)
            session.commit()


# ─────────────────────────────────────────────
# CLASS BOOKINGS
# ─────────────────────────────────────────────
def create_booking(
    member_name: str,
    member_email: str,
    class_type: str,
    trainer: str,
    scheduled_at: datetime.datetime,
    notes: str = "",
    member_id: Optional[int] = None,
) -> ClassBooking:
    with rx.session() as session:
        booking = ClassBooking(
            member_name=member_name,
            member_email=member_email,
            class_type=class_type,
            trainer=trainer,
            scheduled_at=scheduled_at,
            notes=notes or None,
            member_id=member_id,
        )
        session.add(booking)
        session.commit()
        session.refresh(booking)
        return booking


def get_all_bookings(status: Optional[str] = None) -> list[ClassBooking]:
    with rx.session() as session:
        query = session.query(ClassBooking)
        if status:
            query = query.filter(ClassBooking.status == status)
        return query.order_by(ClassBooking.scheduled_at.desc()).all()


def cancel_booking(booking_id: int):
    with rx.session() as session:
        booking = session.get(ClassBooking, booking_id)
        if booking:
            booking.status = "cancelled"
            session.add(booking)
            session.commit()


# ─────────────────────────────────────────────
# CHECK-INS
# ─────────────────────────────────────────────
def log_checkin(member_id: int, member_name: str) -> CheckIn:
    with rx.session() as session:
        checkin = CheckIn(member_id=member_id, member_name=member_name)
        session.add(checkin)
        session.commit()
        # Also update member's last_checkin
        member = session.get(Member, member_id)
        if member:
            member.last_checkin = datetime.datetime.utcnow()
            session.add(member)
            session.commit()
        return checkin


def get_todays_checkins() -> list[CheckIn]:
    with rx.session() as session:
        today = datetime.date.today()
        start = datetime.datetime(today.year, today.month, today.day)
        end = start + datetime.timedelta(days=1)
        return (
            session.query(CheckIn)
            .filter(CheckIn.checked_in_at >= start, CheckIn.checked_in_at < end)
            .all()
        )


# ─────────────────────────────────────────────
# DASHBOARD STATS
# ─────────────────────────────────────────────
def get_dashboard_stats() -> dict:
    with rx.session() as session:
        total_members = session.query(Member).filter(Member.status == "active").count()
        new_contacts = session.query(ContactSubmission).filter(ContactSubmission.status == "new").count()
        today_checkins = len(get_todays_checkins())
        upcoming_bookings = (
            session.query(ClassBooking)
            .filter(
                ClassBooking.status == "confirmed",
                ClassBooking.scheduled_at >= datetime.datetime.utcnow(),
            )
            .count()
        )
        plan_counts = {}
        for plan in ["starter", "forge", "elite"]:
            plan_counts[plan] = (
                session.query(Member)
                .filter(Member.plan == plan, Member.status == "active")
                .count()
            )
        return {
            "total_members": total_members,
            "new_contacts": new_contacts,
            "today_checkins": today_checkins,
            "upcoming_bookings": upcoming_bookings,
            "plan_counts": plan_counts,
        }
