"""Hero section component."""

import reflex as rx

ACCENT = "#e8ff00"


def hero() -> rx.Component:
    return rx.box(
        rx.box(
            position="absolute",
            inset="0",
            background="linear-gradient(135deg, rgba(10,10,10,0.95) 0%, rgba(10,10,10,0.6) 50%, rgba(10,10,10,0.85) 100%)",
            z_index="1",
        ),
        rx.box(
            position="absolute",
            left="-5%",
            top="20%",
            width="60%",
            height="4px",
            background=ACCENT,
            transform="rotate(-8deg)",
            z_index="2",
            opacity="0.6",
        ),
        rx.box(
            rx.vstack(
                rx.text(
                    "FORGE YOUR",
                    font_family="'Barlow Condensed', sans-serif",
                    font_weight="900",
                    font_size="6rem",
                    line_height="0.9",
                    color="white",
                    text_transform="uppercase",
                    letter_spacing="-0.02em",
                ),
                rx.hstack(
                    rx.box(width="3rem", height="6px", background=ACCENT),
                    rx.text(
                        "LIMITS",
                        font_family="'Barlow Condensed', sans-serif",
                        font_weight="900",
                        font_size="6rem",
                        line_height="0.9",
                        color=ACCENT,
                        text_transform="uppercase",
                        letter_spacing="-0.02em",
                    ),
                    align="center",
                    spacing="4",
                ),
                rx.text(
                    "Elite training. Relentless progress. Unmatched results.",
                    font_family="'Barlow', sans-serif",
                    font_weight="300",
                    font_size="1.15rem",
                    color="rgba(255,255,255,0.65)",
                    letter_spacing="0.05em",
                    margin_top="1rem",
                ),
                rx.hstack(
                    rx.link(
                        rx.button(
                            "START TRAINING",
                            background=ACCENT,
                            color="#0a0a0a",
                            font_family="'Barlow Condensed', sans-serif",
                            font_weight="800",
                            font_size="1.1rem",
                            letter_spacing="0.12em",
                            padding="1rem 2.5rem",
                            border="none",
                            cursor="pointer",
                            transition="all 0.25s",
                            _hover={"background": "white", "transform": "translateY(-3px)"},
                        ),
                        href="#programs",
                        text_decoration="none",
                    ),
                    rx.link(
                        rx.button(
                            "VIEW PLANS",
                            background="transparent",
                            color="white",
                            font_family="'Barlow Condensed', sans-serif",
                            font_weight="700",
                            font_size="1.1rem",
                            letter_spacing="0.12em",
                            padding="1rem 2.5rem",
                            border="2px solid rgba(255,255,255,0.3)",
                            cursor="pointer",
                            transition="all 0.25s",
                            _hover={"border_color": ACCENT, "color": ACCENT},
                        ),
                        href="#pricing",
                        text_decoration="none",
                    ),
                    spacing="4",
                    margin_top="2rem",
                    wrap="wrap",
                ),
                rx.hstack(
                    *[
                        rx.hstack(
                            rx.text(b[0], color=ACCENT, font_weight="700", font_size="0.9rem"),
                            rx.text(b[1], color="rgba(255,255,255,0.5)", font_size="0.85rem", font_family="'Barlow', sans-serif"),
                            spacing="2",
                            align="center",
                        )
                        for b in [("✓", "No contracts"), ("✓", "Free first week"), ("✓", "Expert coaches")]
                    ],
                    spacing="6",
                    margin_top="2.5rem",
                    wrap="wrap",
                ),
                align="start",
                spacing="0",
            ),
            position="relative",
            z_index="3",
            max_width="1280px",
            margin="0 auto",
            padding="10rem 4rem 6rem",
        ),
        position="relative",
        min_height="100vh",
        background="linear-gradient(rgba(10,10,10,0.7), rgba(10,10,10,0.7)), url('https://images.unsplash.com/photo-1534438327276-14e5300c3a48?w=1600&q=80') center/cover no-repeat",
        overflow="hidden",
        display="flex",
        align="center",
    )
