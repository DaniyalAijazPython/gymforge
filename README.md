# 🏋️ GymForge — Reflex Fitness Website + Backend

A full-stack gym website built with **Reflex** (Python). Includes a public-facing website and a complete admin dashboard backed by SQLite.

## Project Structure

```
gymforge/
├── rxconfig.py                      # Reflex config + DB url
├── requirements.txt
└── gymforge/
    ├── gymforge.py                  # App entry point + routing
    ├── state.py                     # Public site state (contact form → DB)
    ├── backend/
    │   ├── models.py                # SQLModel database tables
    │   ├── database.py              # CRUD helper functions
    │   └── admin_state.py           # Admin dashboard state + actions
    ├── pages/
    │   └── admin.py                 # Admin dashboard UI
    └── components/
        ├── navbar.py
        ├── hero.py
        ├── stats.py
        ├── programs.py
        ├── trainers.py
        ├── pricing.py
        ├── testimonials.py
        ├── contact.py
        └── footer.py
```

## Database Models

| Table | Description |
|---|---|
| `Member` | Gym members with plan, status, goals |
| `ContactSubmission` | Messages from the website contact form |
| `ClassBooking` | Class/PT session bookings |
| `CheckIn` | Daily member check-in log |
| `Plan` | Membership plan definitions |

## Setup & Run

```bash
# 1. Create and activate virtual environment
python -m venv venv
source venv/bin/activate      # Mac/Linux
venv\Scripts\activate         # Windows

# 2. Install dependencies
pip install -r requirements.txt

# 3. Initialize the database
reflex db init
reflex db migrate

# 4. Run the app
reflex run
```

## Pages

| URL | Description |
|---|---|
| `http://localhost:3000/` | Public gym website |
| `http://localhost:3000/admin` | Admin dashboard (password: `gymforge2025`) |

## Admin Dashboard Features

- **Dashboard** — live stats: members, inquiries, check-ins, bookings + plan breakdown + quick check-in widget
- **Members** — add members, view all, cancel memberships
- **Contacts** — view all form submissions, mark as read
- **Bookings** — create class/PT bookings, cancel bookings

## Changing the Admin Password

In `gymforge/backend/admin_state.py`, line 22:
```python
ADMIN_PASSWORD = "gymforge2025"   # ← change this
```

## Customisation
- **Accent color**: Change `ACCENT = "#e8ff00"` in any component
- **Trainers/Programs/Pricing**: Edit the data lists in each component file
- **DB**: Change `db_url` in `rxconfig.py` to use PostgreSQL in production
