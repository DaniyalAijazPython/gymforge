"""Footer component."""

import reflex as rx

ACCENT = "#e8ff00"


def footer() -> rx.Component:
    return rx.box(
        rx.box(
            rx.flex(
                # Logo + tagline
                rx.vstack(
                    rx.hstack(
                        rx.text(
                            "GYM",
                            font_family="'Barlow Condensed', sans-serif",
                            font_weight="900",
                            font_size="1.8rem",
                            color="white",
                        ),
                        rx.text(
                            "FORGE",
                            font_family="'Barlow Condensed', sans-serif",
                            font_weight="900",
                            font_size="1.8rem",
                            color=ACCENT,
                        ),
                        spacing="0",
                    ),
                    rx.text(
                        "Forge Your Limits.",
                        font_family="'Barlow', sans-serif",
                        font_size="0.88rem",
                        color="rgba(255,255,255,0.3)",
                        font_style="italic",
                    ),
                    align="start",
                    spacing="2",
                ),
                # Links
                rx.vstack(
                    rx.text("EXPLORE", font_family="'Barlow Condensed', sans-serif", font_weight="700", font_size="0.8rem", letter_spacing="0.15em", color="rgba(255,255,255,0.3)", margin_bottom="0.5rem"),
                    *[
                        rx.link(
                            label,
                            href=f"#{href}",
                            font_family="'Barlow', sans-serif",
                            font_size="0.9rem",
                            color="rgba(255,255,255,0.5)",
                            text_decoration="none",
                            _hover={"color": ACCENT},
                            transition="color 0.2s",
                        )
                        for label, href in [
                            ("Programs", "programs"),
                            ("Trainers", "trainers"),
                            ("Pricing", "pricing"),
                            ("Contact", "contact"),
                        ]
                    ],
                    align="start",
                    spacing="3",
                ),
                # Hours
                rx.vstack(
                    rx.text("HOURS", font_family="'Barlow Condensed', sans-serif", font_weight="700", font_size="0.8rem", letter_spacing="0.15em", color="rgba(255,255,255,0.3)", margin_bottom="0.5rem"),
                    *[
                        rx.text(
                            line,
                            font_family="'Barlow', sans-serif",
                            font_size="0.88rem",
                            color="rgba(255,255,255,0.45)",
                        )
                        for line in [
                            "Mon – Fri:  5:00 AM – 11:00 PM",
                            "Saturday:  7:00 AM – 9:00 PM",
                            "Sunday:  8:00 AM – 8:00 PM",
                        ]
                    ],
                    align="start",
                    spacing="3",
                ),
                gap="4rem",
                wrap="wrap",
                justify="between",
            ),
            rx.box(
                height="1px",
                background="rgba(255,255,255,0.07)",
                margin="3rem 0 1.5rem",
            ),
            rx.flex(
                rx.text(
                    "© 2025 GymForge. All rights reserved.",
                    font_family="'Barlow', sans-serif",
                    font_size="0.82rem",
                    color="rgba(255,255,255,0.2)",
                ),
                rx.text(
                    "Built with Reflex · Designed to Dominate",
                    font_family="'Barlow', sans-serif",
                    font_size="0.82rem",
                    color="rgba(255,255,255,0.2)",
                ),
                justify="between",
                wrap="wrap",
                gap="1rem",
            ),
            max_width="1280px",
            margin="0 auto",
            padding="4rem 3rem",
        ),
        background="#070707",
        border_top=f"3px solid {ACCENT}",
    )
