import reflex as rx

config = rx.Config(
    app_name="gymforge",
    db_url="sqlite:///gymforge.db",
    env=rx.Env.DEV,
)
