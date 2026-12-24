# ClassMarker

Lecture attendance for universities. A lecturer opens a session, students scan a QR code, and the register fills in as they check in.

**[Open ClassMarker](https://www.classmarker.online/)**

## What it does

- **QR attendance:** each session has its own code and link, which stop working when the session closes
- **Class list import:** reads Excel, Word and PDF lists, with a preview before anything is saved
- **Reports:** attendance registers exported to PDF and Excel
- **Roles:** separate access for administrators, departments, lecturers and students
- **Audit log:** a record of sensitive actions

## Built with

Django 5, Django REST Framework, HTMX and PostgreSQL. Reports use ReportLab and OpenPyXL. Deployed on Vercel.

## Run it locally

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Without database settings the app uses a local SQLite file. For PostgreSQL, set `DATABASE_URL`. Set `DJANGO_SECRET_KEY` to a long random value in every deployed environment.

To load demo data, choose your own passwords first:

```bash
DEMO_ADMIN_PASSWORD=... DEMO_LECTURER_PASSWORD=... python seed_demo_data.py
```

See [ARCHITECTURE.md](ARCHITECTURE.md) for the design of each module.
