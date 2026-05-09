"""Pricing section."""

import reflex as rx

ACCENT = "#e8ff00"

PLANS = [
    {
        "name": "STARTER",
        "price": "$29",
        "period": "/mo",
        "desc": "Perfect for beginners building the habit.",
        "features": [
            "Gym access (weekdays)",
            "2 group classes/week",
            "Locker room access",
            "Basic fitness assessment",
            "Mobile app access",
        ],
        "missing": ["Personal training sessions", "Nutrition coaching"],
    },
    {
        "name": "FORGE",
        "price": "$59",
        "period": "/mo",
        "desc": "The complete package. Most members choose this.",
        "features": [
            "Unlimited gym access",
            "Unlimited group classes",
            "4 PT sessions/month",
            "Full nutrition guidance",
            "Recovery room access",
            "Priority booking",
            "Mobile app + analytics",
        ],
        "missing": [],
        "featured": True,
    },
    {
        "name": "ELITE",
        "price": "$99",
        "period": "/mo",
        "desc": "For serious athletes with serious goals.",
        "features": [
            "Everything in Forge",
            "Unlimited PT sessions",
            "Custom program design",
            "Competition prep coaching",
            "Supplement consultation",
            "VIP locker room",
            "24/7 gym access",
        ],
        "missing": [],
    },
]


def feature_item(text: str, included: bool = True) -> rx.Component:
    return rx.hstack(
        rx.text(
            "✓" if included else "✗",
            color=ACCENT if included else "rgba(255,255,255,0.2)",
            font_weight="700",
            font_size="0.9rem",
            min_width="1rem",
        ),
        rx.text(
            text,
            font_family="'Barlow', sans-serif",
            font_size="0.9rem",
            color="rgba(255,255,255,0.75)" if included else "rgba(255,255,255,0.25)",
        ),
        align="center",
        spacing="3",
    )


def pricing_card(plan: dict) -> rx.Component:
    is_featured = plan.get("featured", False)
    return rx.box(
        rx.cond(
            is_featured,
            rx.box(
                rx.text(
                    "BEST VALUE",
                    font_family="'Barlow Condensed', sans-serif",
                    font_weight="800",
                    font_size="0.75rem",
                    letter_spacing="0.15em",
                    color="#0a0a0a",
                    text_align="center",
                ),
                background=ACCENT,
                padding="0.4rem",
                width="100%",
            ),
            rx.box(height="2rem"),
        ),
        rx.vstack(
            rx.text(
                plan["name"],
                font_family="'Barlow Condensed', sans-serif",
                font_weight="900",
                font_size="1.4rem",
                letter_spacing="0.15em",
                color=ACCENT if is_featured else "rgba(255,255,255,0.5)",
                text_transform="uppercase",
            ),
            rx.hstack(
                rx.text(
                    plan["price"],
                    font_family="'Barlow Condensed', sans-serif",
                    font_weight="900",
                    font_size="3.5rem",
                    color="white",
                    line_height="1",
                ),
                rx.text(
                    plan["period"],
                    font_family="'Barlow', sans-serif",
                    color="rgba(255,255,255,0.4)",
                    align_self="end",
                    margin_bottom="0.4rem",
                ),
                align="end",
                spacing="1",
            ),
            rx.text(
                plan["desc"],
                font_family="'Barlow', sans-serif",
                font_size="0.88rem",
                color="rgba(255,255,255,0.45)",
                line_height="1.5",
            ),
            rx.box(width="100%", height="1px", background="rgba(255,255,255,0.08)", margin="0.5rem 0"),
            rx.vstack(
                *[feature_item(f, True) for f in plan["features"]],
                *[feature_item(f, False) for f in plan.get("missing", [])],
                align="start",
                spacing="3",
                width="100%",
            ),
            rx.link(
                rx.button(
                    "GET STARTED",
                    background=ACCENT if is_featured else "transparent",
                    color="#0a0a0a" if is_featured else "white",
                    font_family="'Barlow Condensed', sans-serif",
                    font_weight="800",
                    font_size="1rem",
                    letter_spacing="0.12em",
                    padding="0.85rem",
                    border=f"2px solid {ACCENT}" if not is_featured else "none",
                    width="100%",
                    cursor="pointer",
                    transition="all 0.25s",
                    _hover={
                        "background": "white" if is_featured else ACCENT,
                        "color": "#0a0a0a",
                        "border_color": "white" if not is_featured else ACCENT,
                    },
                ),
                href="#contact",
                text_decoration="none",
                width="100%",
            ),
            align="start",
            spacing="4",
            padding="1.5rem 2rem 2rem",
        ),
        background="#141414" if not is_featured else "#181808",
        border=f"1px solid {ACCENT}88" if is_featured else "1px solid rgba(255,255,255,0.07)",
        overflow="hidden",
        flex="1",
        min_width="280px",
        transition="transform 0.3s",
        _hover={"transform": "translateY(-6px)"},
    )


def pricing_section() -> rx.Component:
    return rx.box(
        rx.box(
            rx.vstack(
                rx.hstack(
                    rx.box(width="3rem", height="3px", background=ACCENT),
                    rx.text(
                        "MEMBERSHIP PLANS",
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
                    "INVEST IN YOURSELF",
                    font_family="'Barlow Condensed', sans-serif",
                    font_weight="900",
                    font_size="3rem",
                    color="white",
                    text_transform="uppercase",
                    letter_spacing="-0.01em",
                    line_height="1",
                ),
                rx.text(
                    "No hidden fees. Cancel anytime. First week free on all plans.",
                    font_family="'Barlow', sans-serif",
                    font_size="0.95rem",
                    color="rgba(255,255,255,0.4)",
                ),
                align="start",
                spacing="3",
                margin_bottom="3rem",
            ),
            rx.flex(
                *[pricing_card(p) for p in PLANS],
                gap="1.5rem",
                wrap="wrap",
                align="stretch",
            ),
            max_width="1280px",
            margin="0 auto",
            padding="5rem 3rem",
        ),
        id="pricing",
        background="#0a0a0a",
        border_top="1px solid rgba(255,255,255,0.06)",
    )
