"""Programs section."""

import reflex as rx

ACCENT = "#e8ff00"

PROGRAMS = [
    {
        "icon": "🏋️",
        "title": "STRENGTH",
        "tag": "Powerlifting & Hypertrophy",
        "desc": "Build raw strength and serious muscle mass through progressive overload and compound movements.",
        "details": ["3–5 days/week", "Beginner to Advanced", "Olympic lifting available"],
    },
    {
        "icon": "⚡",
        "title": "HIIT",
        "tag": "High Intensity Interval Training",
        "desc": "Torch calories and skyrocket your conditioning with explosive, high-energy interval sessions.",
        "details": ["4–6 days/week", "All levels", "30–45 min sessions"],
        "featured": True,
    },
    {
        "icon": "🥊",
        "title": "COMBAT",
        "tag": "Boxing & MMA Fitness",
        "desc": "Channel aggression into technique. Get fight-ready cardio and functional strength.",
        "details": ["3–4 days/week", "Beginner friendly", "Sparring available"],
    },
    {
        "icon": "🧘",
        "title": "MOBILITY",
        "tag": "Flexibility & Recovery",
        "desc": "Move better, recover faster, prevent injuries. The missing piece in every fitness plan.",
        "details": ["Daily recommended", "All levels", "Complements any program"],
    },
]


def program_card(program: dict) -> rx.Component:
    is_featured = program.get("featured", False)
    return rx.box(
        # Top accent bar
        rx.box(
            height="4px",
            background=ACCENT if is_featured else "rgba(255,255,255,0.08)",
        ),
        rx.vstack(
            # Icon + featured badge
            rx.hstack(
                rx.text(program["icon"], font_size="2.5rem"),
                rx.cond(
                    is_featured,
                    rx.box(
                        rx.text(
                            "MOST POPULAR",
                            font_family="'Barlow Condensed', sans-serif",
                            font_weight="700",
                            font_size="0.65rem",
                            letter_spacing="0.15em",
                            color="#0a0a0a",
                        ),
                        background=ACCENT,
                        padding="0.2rem 0.6rem",
                        border_radius="2px",
                    ),
                    rx.fragment(),
                ),
                justify="between",
                align="center",
                width="100%",
            ),
            rx.vstack(
                rx.text(
                    program["title"],
                    font_family="'Barlow Condensed', sans-serif",
                    font_weight="900",
                    font_size="2.2rem",
                    color="white",
                    text_transform="uppercase",
                    letter_spacing="0.02em",
                    line_height="1",
                ),
                rx.text(
                    program["tag"],
                    font_family="'Barlow Condensed', sans-serif",
                    font_weight="500",
                    font_size="0.9rem",
                    letter_spacing="0.1em",
                    color=ACCENT,
                    text_transform="uppercase",
                ),
                align="start",
                spacing="1",
            ),
            rx.text(
                program["desc"],
                font_family="'Barlow', sans-serif",
                font_size="0.92rem",
                color="rgba(255,255,255,0.5)",
                line_height="1.65",
            ),
            rx.vstack(
                *[
                    rx.hstack(
                        rx.box(width="6px", height="6px", background=ACCENT, border_radius="50%", flex_shrink="0"),
                        rx.text(d, font_family="'Barlow', sans-serif", font_size="0.88rem", color="rgba(255,255,255,0.65)"),
                        align="center",
                        spacing="3",
                    )
                    for d in program["details"]
                ],
                align="start",
                spacing="2",
            ),
            rx.link(
                rx.button(
                    "LEARN MORE →",
                    background="transparent",
                    color=ACCENT if is_featured else "rgba(255,255,255,0.6)",
                    font_family="'Barlow Condensed', sans-serif",
                    font_weight="700",
                    font_size="0.9rem",
                    letter_spacing="0.12em",
                    padding="0",
                    border="none",
                    cursor="pointer",
                    transition="all 0.2s",
                    _hover={"color": ACCENT, "letter_spacing": "0.18em"},
                ),
                href="#contact",
                text_decoration="none",
            ),
            align="start",
            spacing="5",
            padding="2rem",
        ),
        background="#141414" if not is_featured else "#1a1a0d",
        border=f"1px solid {ACCENT}44" if is_featured else "1px solid rgba(255,255,255,0.07)",
        transition="transform 0.3s, box-shadow 0.3s",
        _hover={
            "transform": "translateY(-6px)",
            "box_shadow": f"0 20px 60px rgba(0,0,0,0.5)",
        },
        flex="1",
        min_width="220px",
    )


def programs_section() -> rx.Component:
    return rx.box(
        rx.box(
            # Section header
            rx.vstack(
                rx.hstack(
                    rx.box(width="3rem", height="3px", background=ACCENT),
                    rx.text(
                        "TRAINING PROGRAMS",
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
                    "CHOOSE YOUR WEAPON",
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
            # Cards grid
            rx.flex(
                *[program_card(p) for p in PROGRAMS],
                gap="1.5rem",
                wrap="wrap",
            ),
            max_width="1280px",
            margin="0 auto",
            padding="5rem 3rem",
        ),
        id="programs",
        background="#0a0a0a",
    )
