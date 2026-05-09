"""Trainers section."""

import reflex as rx

ACCENT = "#e8ff00"

TRAINERS = [
    {
        "name": "MARCUS COLE",
        "role": "Strength & Powerlifting",
        "exp": "12 yrs",
        "certs": "NSCA-CSCS, IPF Coach",
        "img": "https://images.unsplash.com/photo-1567013127542-490d757e51fc?w=400&q=80",
        "specialty": "Squat / Bench / Deadlift",
    },
    {
        "name": "AISHA TORRES",
        "role": "HIIT & Conditioning",
        "exp": "8 yrs",
        "certs": "ACE-CPT, CrossFit L2",
        "img": "https://images.unsplash.com/photo-1594381898411-846e7d193883?w=400&q=80",
        "specialty": "Metabolic Conditioning",
    },
    {
        "name": "JAKE MORRISON",
        "role": "Combat & Boxing",
        "exp": "15 yrs",
        "certs": "USA Boxing Coach",
        "img": "https://images.unsplash.com/photo-1534367507873-d2d7e24c797f?w=400&q=80",
        "specialty": "Technical Boxing & MMA",
    },
]


def trainer_card(trainer: dict) -> rx.Component:
    return rx.box(
        # Image
        rx.box(
            rx.box(
                position="absolute",
                inset="0",
                background="linear-gradient(to top, rgba(10,10,10,0.95) 0%, rgba(10,10,10,0.2) 50%, transparent 100%)",
                z_index="1",
            ),
            rx.box(
                rx.text(
                    trainer["specialty"],
                    font_family="'Barlow Condensed', sans-serif",
                    font_weight="700",
                    font_size="0.8rem",
                    letter_spacing="0.12em",
                    color="#0a0a0a",
                    text_transform="uppercase",
                ),
                background=ACCENT,
                padding="0.3rem 0.75rem",
                position="absolute",
                top="1rem",
                left="1rem",
                z_index="2",
            ),
            position="relative",
            height="320px",
            background=f"url('{trainer['img']}') center/cover no-repeat",
            overflow="hidden",
        ),
        # Info
        rx.vstack(
            rx.text(
                trainer["name"],
                font_family="'Barlow Condensed', sans-serif",
                font_weight="900",
                font_size="1.6rem",
                color="white",
                text_transform="uppercase",
                letter_spacing="0.03em",
                line_height="1",
            ),
            rx.text(
                trainer["role"],
                font_family="'Barlow Condensed', sans-serif",
                font_weight="600",
                font_size="0.95rem",
                letter_spacing="0.1em",
                color=ACCENT,
                text_transform="uppercase",
            ),
            rx.hstack(
                rx.hstack(
                    rx.text("EXP:", font_size="0.75rem", color="rgba(255,255,255,0.4)", font_family="'Barlow', sans-serif"),
                    rx.text(trainer["exp"], font_size="0.85rem", color="white", font_family="'Barlow', sans-serif", font_weight="600"),
                    spacing="2",
                    align="center",
                ),
                rx.box(width="1px", height="1rem", background="rgba(255,255,255,0.15)"),
                rx.text(trainer["certs"], font_size="0.78rem", color="rgba(255,255,255,0.4)", font_family="'Barlow', sans-serif"),
                align="center",
                spacing="3",
                wrap="wrap",
            ),
            align="start",
            spacing="2",
            padding="1.25rem 1.5rem 1.5rem",
        ),
        background="#141414",
        border="1px solid rgba(255,255,255,0.07)",
        overflow="hidden",
        flex="1",
        min_width="280px",
        transition="transform 0.3s, border-color 0.3s",
        _hover={
            "transform": "translateY(-8px)",
            "border_color": f"{ACCENT}55",
        },
    )


def trainers_section() -> rx.Component:
    return rx.box(
        rx.box(
            rx.vstack(
                rx.hstack(
                    rx.box(width="3rem", height="3px", background=ACCENT),
                    rx.text(
                        "EXPERT COACHES",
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
                    "YOUR TEAM OF KILLERS",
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
                *[trainer_card(t) for t in TRAINERS],
                gap="1.5rem",
                wrap="wrap",
            ),
            max_width="1280px",
            margin="0 auto",
            padding="5rem 3rem",
        ),
        id="trainers",
        background="#0d0d0d",
        border_top="1px solid rgba(255,255,255,0.06)",
    )
