"""Navigation bar component."""

import reflex as rx

NAV_LINKS = ["Programs", "Trainers", "Pricing", "Contact"]

LOGO_STYLE = {
    "font_family": "'Barlow Condensed', sans-serif",
    "font_weight": "900",
    "font_size": "2rem",
    "letter_spacing": "0.05em",
    "color": "white",
    "text_transform": "uppercase",
}

ACCENT = "#e8ff00"


def nav_link(text: str) -> rx.Component:
    anchor = text.lower()
    return rx.link(
        text,
        href=f"#{anchor}",
        font_family="'Barlow Condensed', sans-serif",
        font_weight="600",
        font_size="1rem",
        letter_spacing="0.12em",
        text_transform="uppercase",
        color="rgba(255,255,255,0.7)",
        text_decoration="none",
        transition="color 0.2s",
        _hover={"color": ACCENT},
    )


def navbar() -> rx.Component:
    return rx.box(
        rx.flex(
            # Logo
            rx.link(
                rx.hstack(
                    rx.text("GYM", **LOGO_STYLE),
                    rx.text(
                        "FORGE",
                        font_family="'Barlow Condensed', sans-serif",
                        font_weight="900",
                        font_size="2rem",
                        letter_spacing="0.05em",
                        color=ACCENT,
                        text_transform="uppercase",
                    ),
                    spacing="0",
                ),
                href="#",
                text_decoration="none",
            ),
            # Nav links
            rx.hstack(
                *[nav_link(link) for link in NAV_LINKS],
                spacing="8",
                display="flex",
            ),
            # CTA Button
            rx.link(
                rx.button(
                    "JOIN NOW",
                    background=ACCENT,
                    color="#0a0a0a",
                    font_family="'Barlow Condensed', sans-serif",
                    font_weight="800",
                    font_size="0.9rem",
                    letter_spacing="0.15em",
                    padding="0.6rem 1.5rem",
                    border="none",
                    cursor="pointer",
                    transition="all 0.2s",
                    _hover={
                        "background": "white",
                        "transform": "translateY(-2px)",
                    },
                    display="block",
                ),
                href="#contact",
                text_decoration="none",
            ),
            justify="between",
            align="center",
            width="100%",
            max_width="1280px",
            margin="0 auto",
            padding="1.25rem 2rem",
        ),
        position="fixed",
        top="0",
        left="0",
        right="0",
        z_index="1000",
        background="rgba(10,10,10,0.92)",
        backdrop_filter="blur(12px)",
        border_bottom="1px solid rgba(255,255,255,0.06)",
    )
