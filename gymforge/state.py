"""App state — kept separate to avoid circular imports."""

import reflex as rx
from gymforge.backend.database import save_contact


class State(rx.State):
    """Global app state."""
    mobile_menu_open: bool = False
    contact_name: str = ""
    contact_email: str = ""
    contact_message: str = ""
    form_submitted: bool = False
    form_error: str = ""

    def toggle_menu(self):
        self.mobile_menu_open = not self.mobile_menu_open

    def set_name(self, value: str):
        self.contact_name = value

    def set_email(self, value: str):
        self.contact_email = value

    def set_message(self, value: str):
        self.contact_message = value

    def submit_form(self):
        """Save contact form to database."""
        self.form_error = ""
        if not self.contact_name or not self.contact_email:
            self.form_error = "Name and email are required."
            return
        try:
            save_contact(
                name=self.contact_name,
                email=self.contact_email,
                message=self.contact_message,
            )
            self.form_submitted = True
            self.contact_name = ""
            self.contact_email = ""
            self.contact_message = ""
        except Exception as e:
            self.form_error = f"Something went wrong. Please try again."
            print(f"Contact form error: {e}")
