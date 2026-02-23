# djloop

A tiny Django learning project that demonstrates the full Django loop: URL → view → template → response.

## Setup

1) Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

2) Install Django:

```bash
pip install django
```

3) Run migrations:

```bash
python manage.py migrate
```

4) Create a superuser (for admin):

```bash
python manage.py createsuperuser
```

5) Start the server:

```bash
python manage.py runserver
```

Visit:
- Home: `http://127.0.0.1:8000/`
- Guestbook: `http://127.0.0.1:8000/guestbook/`
- About: `http://127.0.0.1:8000/about/`
- Debug: `http://127.0.0.1:8000/debug/request/`
- Admin: `http://127.0.0.1:8000/admin/`

## Commands Used to Create the Project

These are the exact commands you would run from an empty directory:

```bash
django-admin startproject djloop .
python manage.py startapp workshop
```

## Walkthrough (Requirements → Files)

- Project vs app:
  - Project package: `djloop/` (settings, root URLs, ASGI/WSGI)
  - App package: `workshop/` (models, views, templates, URLs)
- URL routing:
  - Project URLs include app URLs: `djloop/urls.py`
  - App URLs route to function views: `workshop/urls.py`
- Function-based views:
  - Views are all functions: `workshop/views.py`
- Templates and inheritance:
  - Base template in project-level `templates/base.html`
  - Child templates in `workshop/templates/workshop/`
- Forms + POST:
  - ModelForm: `workshop/forms.py`
  - POST/Redirect/GET in `workshop/views.py` (guestbook)
- Settings + installed apps:
  - `INSTALLED_APPS` includes `workshop`: `djloop/settings.py`
  - Templates `DIRS` uses project-level `templates/`: `djloop/settings.py`
  - Static CSS loaded via `{% load static %}` in `templates/base.html`
- Model:
  - `GuestbookEntry`: `workshop/models.py`
  - Initial migration: `workshop/migrations/0001_initial.py`
- Admin:
  - Model registered with list display: `workshop/admin.py`
- Debug view:
  - Route: `workshop/urls.py`
  - Template-driven view: `workshop/views.py` and `workshop/templates/workshop/debug_request.html`

## Try This (Small Exercises)

1) Add a new field to `GuestbookEntry` (e.g., `email`) and show it in the template.
2) Add a new page and route (e.g., `/contact/`) using another function-based view.
3) Break the base template on purpose, then fix it by checking inheritance.
4) Add simple validation: require the message to be at least 10 characters.
5) Change the ordering to oldest-first and see how the list changes.
