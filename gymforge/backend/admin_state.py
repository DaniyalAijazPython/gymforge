"""
Admin dashboard state.
Handles all admin actions: viewing members, contacts, bookings,
and dashboard stats. Protected by a simple password check.
"""

import datetime
from typing import Optional
import reflex as rx

from gymforge.backend.database import (
    get_dashboard_stats,
    get_all_contacts,
    get_all_members,
    get_all_bookings,
    create_member,
    create_booking,
    save_contact,
    mark_contact_read,
    cancel_booking,
    deactivate_member,
    log_checkin,
    get_member_by_email,
)
from gymforge.backend.models import Member, ContactSubmission, ClassBooking

# Simple admin password — in production use env var + hashed password
ADMIN_PASSWORD = "gymforge2025"


class AdminState(rx.State):
    """State for the admin dashboard."""

    # Auth
    is_authenticated: bool = False
    password_input: str = ""
    auth_error: str = ""

    # Active tab
    active_tab: str = "dashboard"

    # Dashboard stats
    total_members: int = 0
    new_contacts: int = 0
    today_checkins: int = 0
    upcoming_bookings: int = 0
    plan_starter: int = 0
    plan_forge: int = 0
    plan_elite: int = 0

    # Data lists (stored as dicts for Reflex serialization)
    members: list[dict] = []
    contacts: list[dict] = []
    bookings: list[dict] = []

    # New member form
    new_member_name: str = ""
    new_member_email: str = ""
    new_member_phone: str = ""
    new_member_plan: str = "starter"
    new_member_goals: str = ""
    member_form_error: str = ""
    member_form_success: str = ""

    # New booking form
    booking_name: str = ""
    booking_email: str = ""
    booking_class: str = "HIIT"
    booking_trainer: str = "Aisha Torres"
    booking_date: str = ""
    booking_time: str = "09:00"
    booking_notes: str = ""
    booking_form_error: str = ""
    booking_form_success: str = ""

    # Check-in
    checkin_email: str = ""
    checkin_message: str = ""

    # Loading
    is_loading: bool = False

    # ─── AUTH ─────────────────────────────────

    def set_password(self, value: str):
        self.password_input = value

    def login(self):
        if self.password_input == ADMIN_PASSWORD:
            self.is_authenticated = True
            self.auth_error = ""
            self.password_input = ""
            self.load_dashboard()
        else:
            self.auth_error = "Incorrect password. Try again."

    def logout(self):
        self.is_authenticated = False
        self.active_tab = "dashboard"

    # ─── NAVIGATION ───────────────────────────

    def set_tab(self, tab: str):
        self.active_tab = tab
        if tab == "dashboard":
            self.load_dashboard()
        elif tab == "members":
            self.load_members()
        elif tab == "contacts":
            self.load_contacts()
        elif tab == "bookings":
            self.load_bookings()

    # ─── LOADERS ──────────────────────────────

    def load_dashboard(self):
        self.is_loading = True
        try:
            stats = get_dashboard_stats()
            self.total_members = stats["total_members"]
            self.new_contacts = stats["new_contacts"]
            self.today_checkins = stats["today_checkins"]
            self.upcoming_bookings = stats["upcoming_bookings"]
            self.plan_starter = stats["plan_counts"]["starter"]
            self.plan_forge = stats["plan_counts"]["forge"]
            self.plan_elite = stats["plan_counts"]["elite"]
        except Exception as e:
            print(f"Dashboard load error: {e}")
        finally:
            self.is_loading = False

    def load_members(self):
        self.is_loading = True
        try:
            rows = get_all_members()
            self.members = [
                {
                    "id": m.id,
                    "name": m.name,
                    "email": m.email,
                    "phone": m.phone or "—",
                    "plan": m.plan.upper(),
                    "status": m.status,
                    "goals": m.goals or "—",
                    "joined": m.joined_at.strftime("%b %d, %Y") if m.joined_at else "—",
                }
                for m in rows
            ]
        except Exception as e:
            print(f"Members load error: {e}")
        finally:
            self.is_loading = False

    def load_contacts(self):
        self.is_loading = True
        try:
            rows = get_all_contacts()
            self.contacts = [
                {
                    "id": c.id,
                    "name": c.name,
                    "email": c.email,
                    "message": c.message or "—",
                    "status": c.status,
                    "submitted": c.submitted_at.strftime("%b %d, %Y %H:%M") if c.submitted_at else "—",
                }
                for c in rows
            ]
        except Exception as e:
            print(f"Contacts load error: {e}")
        finally:
            self.is_loading = False

    def load_bookings(self):
        self.is_loading = True
        try:
            rows = get_all_bookings()
            self.bookings = [
                {
                    "id": b.id,
                    "member_name": b.member_name,
                    "member_email": b.member_email,
                    "class_type": b.class_type,
                    "trainer": b.trainer,
                    "scheduled": b.scheduled_at.strftime("%b %d, %Y %H:%M") if b.scheduled_at else "—",
                    "status": b.status,
                    "notes": b.notes or "—",
                }
                for b in rows
            ]
        except Exception as e:
            print(f"Bookings load error: {e}")
        finally:
            self.is_loading = False

    # ─── MEMBER ACTIONS ───────────────────────

    def set_new_member_name(self, v): self.new_member_name = v
    def set_new_member_email(self, v): self.new_member_email = v
    def set_new_member_phone(self, v): self.new_member_phone = v
    def set_new_member_plan(self, v): self.new_member_plan = v
    def set_new_member_goals(self, v): self.new_member_goals = v

    def add_member(self):
        self.member_form_error = ""
        self.member_form_success = ""
        if not self.new_member_name or not self.new_member_email:
            self.member_form_error = "Name and email are required."
            return
        try:
            create_member(
                name=self.new_member_name,
                email=self.new_member_email,
                plan=self.new_member_plan,
                phone=self.new_member_phone,
                goals=self.new_member_goals,
            )
            self.member_form_success = f"Member '{self.new_member_name}' added!"
            self.new_member_name = ""
            self.new_member_email = ""
            self.new_member_phone = ""
            self.new_member_goals = ""
            self.new_member_plan = "starter"
            self.load_members()
        except Exception as e:
            self.member_form_error = f"Error: {str(e)}"

    def cancel_member(self, member_id: int):
        try:
            deactivate_member(member_id)
            self.load_members()
            self.load_dashboard()
        except Exception as e:
            print(f"Cancel member error: {e}")

    # ─── CONTACT ACTIONS ──────────────────────

    def mark_read(self, contact_id: int):
        try:
            mark_contact_read(contact_id)
            self.load_contacts()
            self.load_dashboard()
        except Exception as e:
            print(f"Mark read error: {e}")

    # ─── BOOKING ACTIONS ──────────────────────

    def set_booking_name(self, v): self.booking_name = v
    def set_booking_email(self, v): self.booking_email = v
    def set_booking_class(self, v): self.booking_class = v
    def set_booking_trainer(self, v): self.booking_trainer = v
    def set_booking_date(self, v): self.booking_date = v
    def set_booking_time(self, v): self.booking_time = v
    def set_booking_notes(self, v): self.booking_notes = v

    def add_booking(self):
        self.booking_form_error = ""
        self.booking_form_success = ""
        if not self.booking_name or not self.booking_email or not self.booking_date:
            self.booking_form_error = "Name, email, and date are required."
            return
        try:
            dt_str = f"{self.booking_date} {self.booking_time}"
            scheduled = datetime.datetime.strptime(dt_str, "%Y-%m-%d %H:%M")
            create_booking(
                member_name=self.booking_name,
                member_email=self.booking_email,
                class_type=self.booking_class,
                trainer=self.booking_trainer,
                scheduled_at=scheduled,
                notes=self.booking_notes,
            )
            self.booking_form_success = f"Booking created for {self.booking_name}!"
            self.booking_name = ""
            self.booking_email = ""
            self.booking_date = ""
            self.booking_notes = ""
            self.load_bookings()
            self.load_dashboard()
        except Exception as e:
            self.booking_form_error = f"Error: {str(e)}"

    def cancel_booking_action(self, booking_id: int):
        try:
            cancel_booking(booking_id)
            self.load_bookings()
            self.load_dashboard()
        except Exception as e:
            print(f"Cancel booking error: {e}")

    # ─── CHECK-IN ─────────────────────────────

    def set_checkin_email(self, v): self.checkin_email = v

    def process_checkin(self):
        self.checkin_message = ""
        if not self.checkin_email:
            self.checkin_message = "Enter a member email."
            return
        try:
            member = get_member_by_email(self.checkin_email.strip().lower())
            if not member:
                self.checkin_message = f"No member found with email: {self.checkin_email}"
                return
            if member.status != "active":
                self.checkin_message = f"{member.name}'s membership is {member.status}."
                return
            log_checkin(member.id, member.name)
            self.checkin_message = f"✓ Welcome back, {member.name}! ({member.plan.upper()} member)"
            self.checkin_email = ""
            self.load_dashboard()
        except Exception as e:
            self.checkin_message = f"Error: {str(e)}"
