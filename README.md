# MyBlog — Django Blog

A Django blog with account forms, post management and content discovery. The server-rendered application demonstrates basic full-stack web development.

**Scope:** Educational blog application.

## Features

- Post listing, detail, creation, editing and deletion.
- Categories, tags, search and likes.
- Comment data model and account registration/login templates.
- Django admin, templates and migrations.

## Tech stack

Python, Django, Django Taggit, SQLite, HTML templates, Pillow.

## Repository structure

- `Blog/` — project configuration and URLs
- `posts/` — models, views, forms and templates
- `accounts/` — account forms and templates
- `requirements.txt` — Python dependencies

## Getting started

Use an isolated development environment and a new local database. The SQLite database and uploads are local-only. Export a fresh development secret before running migrations. The first migration creates an empty database; use synthetic data.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
export DJANGO_SECRET_KEY="$(python -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())')"
export DJANGO_DEBUG=1
python manage.py migrate
python manage.py runserver
```

## Data and configuration

Before public deployment, review the tracked SQLite database, uploaded media, Django secret configuration and debug settings. Use synthetic demo records.

## Project status

This overview describes the repository as it exists in source control. A successful build, deployment and production readiness have not been independently verified.
