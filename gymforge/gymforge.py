"""GymForge - A bold fitness & gym website built with Reflex."""

import reflex as rx
from gymforge.state import State
from gymforge.components.navbar import navbar
from gymforge.components.hero import hero
from gymforge.components.stats import stats_section
from gymforge.components.programs import programs_section
from gymforge.components.trainers import trainers_section
from gymforge.components.pricing import pricing_section
from gymforge.components.testimonials import testimonials_section
from gymforge.components.contact import contact_section
from gymforge.components.footer import footer

# Import admin components directly
from gymforge.backend.admin_state import AdminState
from gymforge.pages.admin import admin_page


def index() -> rx.Component:
    return rx.box(
        navbar(),
        hero(),
        stats_section(),
        programs_section(),
        trainers_section(),
        pricing_section(),
        testimonials_section(),
        contact_section(),
        footer(),
        background="#0a0a0a",
        font_family="'Barlow Condensed', sans-serif",
    )


def admin() -> rx.Component:
    """Admin page wrapper — function name matches route."""
    return admin_page()


app = rx.App(
    stylesheets=[
        "https://fonts.googleapis.com/css2?family=Barlow+Condensed:ital,wght@0,300;0,400;0,600;0,700;0,800;0,900;1,700&family=Barlow:wght@300;400;500;600&display=swap",
    ],
    style={
        "font_family": "'Barlow', sans-serif",
        "*": {"box_sizing": "border-box"},
        "body": {"margin": "0", "padding": "0"},
    },
)

app.add_page(index, route="/", title="GymForge — Forge Your Limits")
app.add_page(admin, route="/admin", title="GymForge Admin")
