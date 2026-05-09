"""Testimonials section."""

import reflex as rx

ACCENT = "#e8ff00"

TESTIMONIALS = [
    {
        "quote": "GymForge didn't just change my body. It changed my mindset. Down 40 lbs and deadlifting 2x bodyweight in 8 months.",
        "name": "Ryan K.",
        "role": "Member since 2022",
        "stars": 5,
    },
    {
        "quote": "The coaches here actually care. Aisha pushed me harder than I've ever pushed myself. Best investment I've ever made.",
        "name": "Priya S.",
        "role": "HIIT & Conditioning",
        "stars": 5,
    },
    {
        "quote": "Went from zero athletic background to competing in my first powerlifting meet. Marcus built my foundation from the ground up.",
        "name": "Tom B.",
        "role": "Strength Program",
        "stars": 5,
    },
]


def stars(n: int) -> rx.Component:
    return rx.hstack(
        *[rx.text("★", color=ACCENT, font_size="1rem") for _ in range(n)],
        spacing="1",
    )


def testimonial_card(t: dict) -> rx.Component:
    return rx.box(
        rx.vstack(
            stars(t["stars"]),
            rx.text(
                f'"{t["quote"]}"',
                font_family="'Barlow', sans-serif",
                font_size="0.98rem",
                color="rgba(255,255,255,0.8)",
                line_height="1.7",
                font_style="italic",
            ),
            rx.hstack(
                rx.box(width="2rem", height="2px", background=ACCENT),
                rx.vstack(
                    rx.text(
                        t["name"],
                        font_family="'Barlow Condensed', sans-serif",
                        font_weight="700",
                        font_size="1rem",
                        color="white",
                        letter_spacing="0.05em",
                    ),
                    rx.text(
                        t["role"],
                        font_family="'Barlow', sans-serif",
                        font_size="0.8rem",
                        color="rgba(255,255,255,0.4)",
                    ),
                    align="start",
                    spacing="0",
                ),
                align="center",
                spacing="3",
            ),
            align="start",
            spacing="5",
        ),
        padding="2rem",
        background="#141414",
        border="1px solid rgba(255,255,255,0.07)",
        border_left=f"3px solid {ACCENT}",
        flex="1",
        min_width="280px",
        transition="transform 0.3s",
        _hover={"transform": "translateY(-4px)"},
    )


def testimonials_section() -> rx.Component:
    return rx.box(
        rx.box(
            rx.vstack(
                rx.hstack(
                    rx.box(width="3rem", height="3px", background=ACCENT),
                    rx.text(
                        "SUCCESS STORIES",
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
                    "REAL PEOPLE. REAL RESULTS.",
                    font_family="'Barlow Condensed', sans-serif",
                    font_weight="900",
                    font_size="3rem",
                    color="white",
                    text_transform="uppercase",
                    letter_spacing="-0.01em",
                    line_height="1",
                ),
                align="start",
                spacing="3",
                margin_bottom="3rem",
            ),
            rx.flex(
                *[testimonial_card(t) for t in TESTIMONIALS],
                gap="1.5rem",
                wrap="wrap",
            ),
            max_width="1280px",
            margin="0 auto",
            padding="5rem 3rem",
        ),
        background="#0d0d0d",
        border_top="1px solid rgba(255,255,255,0.06)",
    )
