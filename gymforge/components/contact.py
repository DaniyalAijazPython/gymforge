"""Contact section."""

import reflex as rx
from gymforge.state import State

ACCENT = "#e8ff00"

INPUT_STYLE = {
    "background": "rgba(255,255,255,0.05)",
    "border": "1px solid rgba(255,255,255,0.1)",
    "color": "white",
    "font_family": "'Barlow', sans-serif",
    "font_size": "1rem",                          
    "padding": "0.4rem 0.85rem",                   
    "width": "100%",
    "outline": "none",
    "_focus": {"border_color": "#e8ff00"},
    "_placeholder": {"color": "rgba(255,255,255,0.55)"},   
}

def contact_section() -> rx.Component:
    return rx.box(
        rx.box(
            rx.flex(
                # Left: info
                rx.vstack(
                    rx.hstack(
                        rx.box(width="3rem", height="3px", background=ACCENT),
                        rx.text(
                            "GET IN TOUCH",
                            font_family="'Barlow Condensed', sans-serif",
                            font_weight="700",
                            font_size="0.85rem",
                            letter_spacing="0.2em",
                            color=ACCENT,
                        ),
                        align="center",
                        spacing="3",
                    ),
                    rx.text(
                        "READY TO START?",
                        font_family="'Barlow Condensed', sans-serif",
                        font_weight="900",
                        font_size="3rem",
                        color="white",
                        text_transform="uppercase",
                        letter_spacing="-0.01em",
                        line_height="1",
                    ),
                    rx.text(
                        "Drop us a message and a coach will reach out within 24 hours to plan your first session.",
                        font_family="'Barlow', sans-serif",
                        font_size="1rem",
                        color="rgba(255,255,255,0.45)",
                        line_height="1.7",
                        max_width="420px",
                    ),
                    # Contact info
                    rx.vstack(
                        *[
                            rx.hstack(
                                rx.text(icon, font_size="1.1rem"),
                                rx.text(
                                    info,
                                    font_family="'Barlow', sans-serif",
                                    font_size="0.92rem",
                                    color="rgba(255,255,255,0.55)",
                                ),
                                align="center",
                                spacing="3",
                            )
                            for icon, info in [
                                ("📍", "123 Iron District, Forge City, FC 00001"),
                                ("📞", "+1 (555) 467-3763"),
                                ("⏰", "Mon–Fri: 5am–11pm | Sat–Sun: 7am–9pm"),
                            ]
                        ],
                        align="start",
                        spacing="4",
                        margin_top="1rem",
                    ),
                    align="start",
                    spacing="5",
                    flex="1",
                    min_width="300px",
                ),
                # Right: form
                rx.box(
                    rx.cond(
                        State.form_submitted,
                        rx.vstack(
                            rx.text("✓", font_size="3rem", color=ACCENT),
                            rx.text(
                                "MESSAGE SENT!",
                                font_family="'Barlow Condensed', sans-serif",
                                font_weight="900",
                                font_size="2rem",
                                color="white",
                            ),
                            rx.text(
                                "We'll be in touch within 24 hours.",
                                font_family="'Barlow', sans-serif",
                                color="rgba(255,255,255,0.5)",
                            ),
                            align="center",
                            justify="center",
                            height="300px",
                        ),
                        rx.vstack(
                            rx.input(
                                placeholder="Your name",
                                value=State.contact_name,
                                on_change=State.set_name,
                                **INPUT_STYLE,
                            ),
                            rx.input(
                                placeholder="Email address",
                                value=State.contact_email,
                                on_change=State.set_email,
                                type="email",
                                **INPUT_STYLE,
                            ),
                            rx.text_area(
                                placeholder="Tell us about your goals...",
                                value=State.contact_message,
                                on_change=State.set_message,
                                rows="4",
                                **INPUT_STYLE,
                            ),
                            rx.button(
                                "SEND MESSAGE →",
                                on_click=State.submit_form,
                                background=ACCENT,
                                color="#0a0a0a",
                                font_family="'Barlow Condensed', sans-serif",
                                font_weight="800",
                                font_size="1.35rem",
                                letter_spacing="0.12em",
                                padding="1rem",
                                border="none",
                                width="100%",
                                cursor="pointer",
                                transition="all 0.25s",
                                _hover={
                                    "background": "white",
                                    "transform": "translateY(-2px)",
                                },
                            ),
                            align="start",
                            spacing="4",
                            width="100%",
                        ),
                    ),
                    padding="2.5rem",
                    background="#141414",
                    border="1px solid rgba(255,255,255,0.07)",
                    flex="1",
                    min_width="320px",
                ),
                gap="4rem",
                wrap="wrap",
                align="start",
            ),
            max_width="1280px",
            margin="0 auto",
            padding="5rem 3rem",
        ),
        id="contact",
        background="#0a0a0a",
        border_top="1px solid rgba(255,255,255,0.06)",
    )
