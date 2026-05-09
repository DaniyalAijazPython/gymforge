"""Stats section."""

import reflex as rx

ACCENT = "#e8ff00"

STATS = [
    ("12+", "Years of Excellence"),
    ("5,000+", "Members Trained"),
    ("98%", "Satisfaction Rate"),
    ("40+", "Expert Coaches"),
]


def stat_card(number: str, label: str) -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.text(
                number,
                font_family="'Barlow Condensed', sans-serif",
                font_weight="900",
                font_size="3rem",
                color=ACCENT,
                line_height="1",
            ),
            rx.box(width="2rem", height="3px", background="rgba(255,255,255,0.2)"),
            rx.text(
                label,
                font_family="'Barlow Condensed', sans-serif",
                font_weight="600",
                font_size="1rem",
                letter_spacing="0.1em",
                text_transform="uppercase",
                color="rgba(255,255,255,0.55)",
            ),
            align="center",
            spacing="3",
        ),
        padding="1.75rem",
        flex="1",
        min_width="150px",
        text_align="center",
        border_right="1px solid rgba(255,255,255,0.08)",
        _last={"border_right": "none"},
    )


def stats_section() -> rx.Component:
    return rx.box(
        rx.flex(
            *[stat_card(s[0], s[1]) for s in STATS],
            direction="row",
            wrap="wrap",
            max_width="1280px",
            margin="0 auto",
            width="100%",
        ),
        background="#111111",
        border_top=f"3px solid {ACCENT}",
        border_bottom="1px solid rgba(255,255,255,0.06)",
        padding="0 2rem",
    )
