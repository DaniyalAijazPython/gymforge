"""Admin dashboard page."""

import reflex as rx
from gymforge.backend.admin_state import AdminState

ACCENT = "#e8ff00"
BG = "#0a0a0a"
CARD = "#141414"
BORDER = "rgba(255,255,255,0.08)"

INPUT_STYLE = {
    "background": "rgba(255,255,255,0.05)",
    "border": f"1px solid {BORDER}",
    "color": "white",
    "font_family": "'Barlow', sans-serif",
    "font_size": "1rem",
    "padding": "0.45rem 0.9rem",
    "width": "100%",
    "_focus": {"border_color": ACCENT},
    "_placeholder": {"color": "rgba(255,255,255,0.25)"},
}

SELECT_STYLE = {
    **INPUT_STYLE,
    "cursor": "pointer",
}


def heading(text: str) -> rx.Component:
    return rx.text(
        text,
        font_family="'Barlow Condensed', sans-serif",
        font_weight="900",
        font_size="1.6rem",
        color="white",
        text_transform="uppercase",
        letter_spacing="0.05em",
        margin_bottom="1.5rem",
    )


def stat_box(label: str, value) -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.text(value, font_family="'Barlow Condensed', sans-serif", font_weight="900", font_size="2.5rem", color=ACCENT, line_height="1"),
            rx.text(label, font_size="0.8rem", color="rgba(255,255,255,0.45)", font_family="'Barlow', sans-serif", letter_spacing="0.08em", text_transform="uppercase"),
            align="center",
            spacing="2",
        ),
        background=CARD,
        border=f"1px solid {BORDER}",
        border_top=f"3px solid {ACCENT}",
        padding="1.5rem",
        text_align="center",
        flex="1",
        min_width="160px",
    )


def tab_btn(label: str, tab: str) -> rx.Component:
    return rx.button(
        label,
        on_click=AdminState.set_tab(tab),
        background=rx.cond(AdminState.active_tab == tab, ACCENT, "transparent"),
        color=rx.cond(AdminState.active_tab == tab, "#0a0a0a", "rgba(255,255,255,0.55)"),
        font_family="'Barlow Condensed', sans-serif",
        font_weight="700",
        font_size="0.9rem",
        letter_spacing="0.1em",
        padding="0.6rem 1.25rem",
        border="none",
        cursor="pointer",
        transition="all 0.2s",
        _hover={"color": ACCENT if True else ""},
    )


# ─── LOGIN PAGE ───────────────────────────────────────────────
def login_page() -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.hstack(
                rx.text("GYM", font_family="'Barlow Condensed', sans-serif", font_weight="900", font_size="2rem", color="white"),
                rx.text("FORGE", font_family="'Barlow Condensed', sans-serif", font_weight="900", font_size="2rem", color=ACCENT),
                spacing="0",
            ),
            rx.text("ADMIN PORTAL", font_family="'Barlow Condensed', sans-serif", font_weight="600", font_size="0.85rem", letter_spacing="0.25em", color="rgba(255,255,255,0.3)"),
            rx.box(height="2rem"),
            rx.input(placeholder="Enter admin password", type="password", value=AdminState.password_input, on_change=AdminState.set_password, on_key_up=lambda e: rx.cond(e == "Enter", AdminState.login(), rx.console_log(""))),
            rx.cond(
                AdminState.auth_error != "",
                rx.text(AdminState.auth_error, color="#ff4444", font_size="0.85rem", font_family="'Barlow', sans-serif"),
                rx.fragment(),
            ),
            rx.button(
                "LOGIN →",
                on_click=AdminState.login,
                background=ACCENT,
                color="#0a0a0a",
                font_family="'Barlow Condensed', sans-serif",
                font_weight="800",
                font_size="1rem",
                letter_spacing="0.12em",
                padding="0.75rem 2rem",
                border="none",
                width="100%",
                cursor="pointer",
                _hover={"background": "white"},
            ),
            align="center",
            spacing="4",
            width="340px",
        ),
        display="flex",
        justify_content="center",
        align_items="center",
        min_height="100vh",
        background=BG,
        font_family="'Barlow', sans-serif",
    )


# ─── DASHBOARD TAB ────────────────────────────────────────────
def dashboard_tab() -> rx.Component:
    return rx.vstack(
        heading("Dashboard Overview"),
        rx.flex(
            stat_box("Active Members", AdminState.total_members),
            stat_box("New Inquiries", AdminState.new_contacts),
            stat_box("Check-ins Today", AdminState.today_checkins),
            stat_box("Upcoming Bookings", AdminState.upcoming_bookings),
            gap="1rem",
            wrap="wrap",
        ),
        rx.box(height="1rem"),
        # Plan breakdown
        rx.box(
            rx.text("MEMBERSHIP BREAKDOWN", font_family="'Barlow Condensed', sans-serif", font_weight="700", font_size="0.8rem", letter_spacing="0.15em", color="rgba(255,255,255,0.35)", margin_bottom="1rem"),
            rx.flex(
                *[
                    rx.box(
                        rx.vstack(
                            rx.text(label, font_size="0.75rem", color="rgba(255,255,255,0.4)", font_family="'Barlow', sans-serif", text_transform="uppercase", letter_spacing="0.1em"),
                            rx.text(count, font_family="'Barlow Condensed', sans-serif", font_weight="900", font_size="2rem", color=color),
                            align="center",
                            spacing="1",
                        ),
                        background=CARD,
                        border=f"1px solid {BORDER}",
                        padding="1.25rem 2rem",
                        text_align="center",
                        flex="1",
                        min_width="120px",
                    )
                    for label, count, color in [
                        ("Starter", AdminState.plan_starter, "rgba(255,255,255,0.6)"),
                        ("Forge", AdminState.plan_forge, ACCENT),
                        ("Elite", AdminState.plan_elite, "#ff9900"),
                    ]
                ],
                gap="1rem",
                wrap="wrap",
            ),
            background=CARD,
            border=f"1px solid {BORDER}",
            padding="1.5rem",
        ),
        rx.box(height="1rem"),
        # Quick check-in widget
        rx.box(
            rx.text("QUICK CHECK-IN", font_family="'Barlow Condensed', sans-serif", font_weight="700", font_size="0.8rem", letter_spacing="0.15em", color="rgba(255,255,255,0.35)", margin_bottom="1rem"),
            rx.hstack(
                rx.input(
                        placeholder="Member email",
                        value=AdminState.checkin_email,
                        on_change=AdminState.set_checkin_email,
                        **{
                            **INPUT_STYLE,
                            "width": "auto",
                            "flex": "1",
                            "font_size": "1rem",       
                            "padding": "0.5rem 0.65rem",    
                        }
                    ),
                rx.button(
                    "CHECK IN",
                    on_click=AdminState.process_checkin,
                    background=ACCENT,
                    color="#0a0a0a",
                    font_family="'Barlow Condensed', sans-serif",
                    font_weight="800",
                    font_size="0.9rem",
                    letter_spacing="0.1em",
                    padding="0.65rem 1.25rem",
                    border="none",
                    cursor="pointer",
                    white_space="nowrap",
                    _hover={"background": "white"},
                ),
                spacing="3",
                align="center",
            ),
            rx.cond(
                AdminState.checkin_message != "",
                rx.text(AdminState.checkin_message, color=rx.cond(AdminState.checkin_message.startswith("✓"), ACCENT, "#ff6b6b"), font_size="0.9rem", margin_top="0.75rem", font_family="'Barlow', sans-serif"),
                rx.fragment(),
            ),
            background=CARD,
            border=f"1px solid {BORDER}",
            padding="1.5rem",
        ),
        align="start",
        spacing="0",
        width="100%",
    )


# ─── MEMBERS TAB ──────────────────────────────────────────────
def members_tab() -> rx.Component:
    return rx.vstack(
        heading("Members"),
        # Add member form
        rx.box(
            rx.text("ADD NEW MEMBER", font_family="'Barlow Condensed', sans-serif", font_weight="700", font_size="0.8rem", letter_spacing="0.15em", color="rgba(255,255,255,0.35)", margin_bottom="1rem"),
            rx.flex(
                rx.input(placeholder="Full name *", value=AdminState.new_member_name, on_change=AdminState.set_new_member_name, **INPUT_STYLE),
                rx.input(placeholder="Email *", value=AdminState.new_member_email, on_change=AdminState.set_new_member_email, **INPUT_STYLE),
                rx.input(placeholder="Phone", value=AdminState.new_member_phone, on_change=AdminState.set_new_member_phone, **INPUT_STYLE),
                rx.select(
                    ["starter", "forge", "elite"],
                    value=AdminState.new_member_plan,
                    on_change=AdminState.set_new_member_plan,
                    **SELECT_STYLE,
                ),
                rx.input(placeholder="Goals (optional)", value=AdminState.new_member_goals, on_change=AdminState.set_new_member_goals, **INPUT_STYLE),
                gap="0.75rem",
                wrap="wrap",
            ),
            rx.hstack(
                rx.button(
                    "ADD MEMBER",
                    on_click=AdminState.add_member,
                    background=ACCENT,
                    color="#0a0a0a",
                    font_family="'Barlow Condensed', sans-serif",
                    font_weight="800",
                    font_size="0.9rem",
                    letter_spacing="0.1em",
                    padding="0.65rem 1.5rem",
                    border="none",
                    cursor="pointer",
                    margin_top="0.75rem",
                    _hover={"background": "white"},
                ),
                rx.cond(AdminState.member_form_error != "", rx.text(AdminState.member_form_error, color="#ff6b6b", font_size="0.85rem", font_family="'Barlow', sans-serif", margin_top="0.75rem"), rx.fragment()),
                rx.cond(AdminState.member_form_success != "", rx.text(AdminState.member_form_success, color=ACCENT, font_size="0.85rem", font_family="'Barlow', sans-serif", margin_top="0.75rem"), rx.fragment()),
                align="center",
                spacing="4",
            ),
            background=CARD,
            border=f"1px solid {BORDER}",
            padding="1.5rem",
            margin_bottom="1.5rem",
        ),
        # Members table
        rx.box(
            rx.foreach(
                AdminState.members,
                lambda m: rx.box(
                    rx.flex(
                        rx.vstack(
                            rx.text(m["name"], font_weight="600", color="white", font_size="0.95rem"),
                            rx.text(m["email"], font_size="0.8rem", color="rgba(255,255,255,0.4)"),
                            align="start",
                            spacing="0",
                            flex="2",
                            min_width="150px",
                        ),
                        rx.box(
                            rx.text(m["plan"], font_family="'Barlow Condensed', sans-serif", font_weight="700", font_size="0.75rem", letter_spacing="0.1em",
                                    color=rx.cond(m["plan"] == "ELITE", "#ff9900", rx.cond(m["plan"] == "FORGE", ACCENT, "rgba(255,255,255,0.6)"))),
                            background="rgba(255,255,255,0.05)",
                            padding="0.2rem 0.6rem",
                            border_radius="2px",
                        ),
                        rx.text(m["joined"], font_size="0.8rem", color="rgba(255,255,255,0.35)", min_width="100px"),
                        rx.text(m["status"], font_size="0.8rem", color=rx.cond(m["status"] == "active", ACCENT, "#ff6b6b")),
                        rx.button(
                            "Cancel",
                            on_click=AdminState.cancel_member(m["id"]),
                            background="transparent",
                            color="#ff6b6b",
                            border="1px solid #ff6b6b",
                            font_size="0.75rem",
                            padding="0.25rem 0.6rem",
                            cursor="pointer",
                            font_family="'Barlow', sans-serif",
                            _hover={"background": "#ff6b6b", "color": "white"},
                        ),
                        gap="1rem",
                        align="center",
                        wrap="wrap",
                    ),
                    border_bottom=f"1px solid {BORDER}",
                    padding="1rem 0",
                ),
            ),
            background=CARD,
            border=f"1px solid {BORDER}",
            padding="0 1.5rem",
        ),
        align="start",
        spacing="0",
        width="100%",
    )


# ─── CONTACTS TAB ─────────────────────────────────────────────
def contacts_tab() -> rx.Component:
    return rx.vstack(
        heading("Contact Submissions"),
        rx.box(
            rx.foreach(
                AdminState.contacts,
                lambda c: rx.box(
                    rx.flex(
                        rx.vstack(
                            rx.hstack(
                                rx.text(c["name"], font_weight="600", color="white", font_size="0.95rem"),
                                rx.cond(
                                    c["status"] == "new",
                                    rx.box(rx.text("NEW", font_size="0.65rem", font_weight="700", color="#0a0a0a", letter_spacing="0.1em"), background=ACCENT, padding="0.1rem 0.4rem"),
                                    rx.fragment(),
                                ),
                                align="center",
                                spacing="2",
                            ),
                            rx.text(c["email"], font_size="0.8rem", color="rgba(255,255,255,0.4)"),
                            rx.text(c["message"], font_size="0.85rem", color="rgba(255,255,255,0.6)", max_width="500px"),
                            align="start",
                            spacing="1",
                            flex="1",
                        ),
                        rx.vstack(
                            rx.text(c["submitted"], font_size="0.75rem", color="rgba(255,255,255,0.3)"),
                            rx.cond(
                                c["status"] == "new",
                                rx.button(
                                    "Mark Read",
                                    on_click=AdminState.mark_read(c["id"]),
                                    background="transparent",
                                    color=ACCENT,
                                    border=f"1px solid {ACCENT}",
                                    font_size="0.75rem",
                                    padding="0.25rem 0.6rem",
                                    cursor="pointer",
                                    font_family="'Barlow', sans-serif",
                                    _hover={"background": ACCENT, "color": "#0a0a0a"},
                                ),
                                rx.fragment(),
                            ),
                            align="end",
                            spacing="2",
                        ),
                        gap="1rem",
                        align="start",
                        justify="between",
                    ),
                    border_bottom=f"1px solid {BORDER}",
                    padding="1.25rem 0",
                    opacity=rx.cond(c["status"] == "new", "1", "0.5"),
                ),
            ),
            background=CARD,
            border=f"1px solid {BORDER}",
            padding="0 1.5rem",
        ),
        align="start",
        spacing="0",
        width="100%",
    )


# ─── BOOKINGS TAB ─────────────────────────────────────────────
def bookings_tab() -> rx.Component:
    return rx.vstack(
        heading("Class Bookings"),
        # Add booking form
        rx.box(
            rx.text("CREATE BOOKING", font_family="'Barlow Condensed', sans-serif", font_weight="700", font_size="0.8rem", letter_spacing="0.15em", color="rgba(255,255,255,0.35)", margin_bottom="1rem"),
            rx.flex(
                rx.input(placeholder="Member name *", value=AdminState.booking_name, on_change=AdminState.set_booking_name, **INPUT_STYLE),
                rx.input(placeholder="Member email *", value=AdminState.booking_email, on_change=AdminState.set_booking_email, **INPUT_STYLE),
                rx.select(
                    ["HIIT", "Strength", "Combat", "Mobility"],
                    value=AdminState.booking_class,
                    on_change=AdminState.set_booking_class,
                    **SELECT_STYLE,
                ),
                rx.select(
                    ["Aisha Torres", "Marcus Cole", "Jake Morrison"],
                    value=AdminState.booking_trainer,
                    on_change=AdminState.set_booking_trainer,
                    **SELECT_STYLE,
                ),
                rx.input(type="date", value=AdminState.booking_date, on_change=AdminState.set_booking_date, **INPUT_STYLE),
                rx.input(type="time", value=AdminState.booking_time, on_change=AdminState.set_booking_time, **INPUT_STYLE),
                rx.input(placeholder="Notes (optional)", value=AdminState.booking_notes, on_change=AdminState.set_booking_notes, **INPUT_STYLE),
                gap="0.75rem",
                wrap="wrap",
            ),
            rx.hstack(
                rx.button(
                    "CREATE BOOKING",
                    on_click=AdminState.add_booking,
                    background=ACCENT,
                    color="#0a0a0a",
                    font_family="'Barlow Condensed', sans-serif",
                    font_weight="800",
                    font_size="0.9rem",
                    letter_spacing="0.1em",
                    padding="0.65rem 1.5rem",
                    border="none",
                    cursor="pointer",
                    margin_top="0.75rem",
                    _hover={"background": "white"},
                ),
                rx.cond(AdminState.booking_form_error != "", rx.text(AdminState.booking_form_error, color="#ff6b6b", font_size="0.85rem", font_family="'Barlow', sans-serif", margin_top="0.75rem"), rx.fragment()),
                rx.cond(AdminState.booking_form_success != "", rx.text(AdminState.booking_form_success, color=ACCENT, font_size="0.85rem", font_family="'Barlow', sans-serif", margin_top="0.75rem"), rx.fragment()),
                align="center",
                spacing="4",
            ),
            background=CARD,
            border=f"1px solid {BORDER}",
            padding="1.5rem",
            margin_bottom="1.5rem",
        ),
        # Bookings list
        rx.box(
            rx.foreach(
                AdminState.bookings,
                lambda b: rx.box(
                    rx.flex(
                        rx.vstack(
                            rx.text(b["member_name"], font_weight="600", color="white", font_size="0.95rem"),
                            rx.text(b["member_email"], font_size="0.8rem", color="rgba(255,255,255,0.4)"),
                            align="start",
                            spacing="0",
                            flex="1",
                            min_width="140px",
                        ),
                        rx.vstack(
                            rx.text(b["class_type"], font_family="'Barlow Condensed', sans-serif", font_weight="700", font_size="0.9rem", color=ACCENT),
                            rx.text(b["trainer"], font_size="0.8rem", color="rgba(255,255,255,0.4)"),
                            align="start",
                            spacing="0",
                            min_width="130px",
                        ),
                        rx.text(b["scheduled"], font_size="0.8rem", color="rgba(255,255,255,0.5)", min_width="130px"),
                        rx.text(b["status"], font_size="0.8rem", color=rx.cond(b["status"] == "confirmed", ACCENT, "#ff6b6b")),
                        rx.cond(
                            b["status"] == "confirmed",
                            rx.button(
                                "Cancel",
                                on_click=AdminState.cancel_booking_action(b["id"]),
                                background="transparent",
                                color="#ff6b6b",
                                border="1px solid #ff6b6b",
                                font_size="0.75rem",
                                padding="0.25rem 0.6rem",
                                cursor="pointer",
                                font_family="'Barlow', sans-serif",
                                _hover={"background": "#ff6b6b", "color": "white"},
                            ),
                            rx.fragment(),
                        ),
                        gap="1rem",
                        align="center",
                        wrap="wrap",
                    ),
                    border_bottom=f"1px solid {BORDER}",
                    padding="1rem 0",
                ),
            ),
            background=CARD,
            border=f"1px solid {BORDER}",
            padding="0 1.5rem",
        ),
        align="start",
        spacing="0",
        width="100%",
    )


# ─── FULL ADMIN PAGE ──────────────────────────────────────────
def admin_page() -> rx.Component:
    return rx.cond(
        AdminState.is_authenticated,
        # Authenticated: show dashboard
        rx.box(
            # Top bar
            rx.box(
                rx.flex(
                    rx.hstack(
                        rx.text("GYM", font_family="'Barlow Condensed', sans-serif", font_weight="900", font_size="1.5rem", color="white"),
                        rx.text("FORGE", font_family="'Barlow Condensed', sans-serif", font_weight="900", font_size="1.5rem", color=ACCENT),
                        rx.text("ADMIN", font_family="'Barlow Condensed', sans-serif", font_weight="400", font_size="1rem", letter_spacing="0.2em", color="rgba(255,255,255,0.3)"),
                        spacing="2",
                        align="center",
                    ),
                    rx.hstack(
                        tab_btn("Dashboard", "dashboard"),
                        tab_btn("Members", "members"),
                        tab_btn("Contacts", "contacts"),
                        tab_btn("Bookings", "bookings"),
                        spacing="1",
                    ),
                    rx.button(
                        "LOGOUT",
                        on_click=AdminState.logout,
                        background="transparent",
                        color="rgba(255,255,255,0.4)",
                        border="1px solid rgba(255,255,255,0.15)",
                        font_family="'Barlow Condensed', sans-serif",
                        font_weight="600",
                        font_size="0.8rem",
                        letter_spacing="0.1em",
                        padding="0.4rem 0.9rem",
                        cursor="pointer",
                        _hover={"color": "white", "border_color": "white"},
                    ),
                    justify="between",
                    align="center",
                    max_width="1400px",
                    margin="0 auto",
                    padding="1rem 2rem",
                    wrap="wrap",
                    gap="1rem",
                ),
                background="#0d0d0d",
                border_bottom=f"1px solid {BORDER}",
                position="sticky",
                top="0",
                z_index="100",
            ),
            # Main content
            rx.box(
                rx.cond(AdminState.active_tab == "dashboard", dashboard_tab(), rx.fragment()),
                rx.cond(AdminState.active_tab == "members", members_tab(), rx.fragment()),
                rx.cond(AdminState.active_tab == "contacts", contacts_tab(), rx.fragment()),
                rx.cond(AdminState.active_tab == "bookings", bookings_tab(), rx.fragment()),
                max_width="1400px",
                margin="0 auto",
                padding="2rem",
            ),
            background=BG,
            min_height="100vh",
            font_family="'Barlow', sans-serif",
        ),
        # Not authenticated: show login
        login_page(),
    )
