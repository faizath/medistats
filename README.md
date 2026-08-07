<div align="center">

<h1>
  <img src="medistats/static/medistats.png" alt="Medistats logo" width="72" align="center" />
  Medistats
</h1>

**Simple, self-hosted medical data logging.**

[**Live app → medistats.faizath.com**](https://medistats.faizath.com/)

[![Django](https://img.shields.io/badge/Django-4.1-092E20?logo=django&logoColor=white)](https://www.djangoproject.com/)
[![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Bootstrap](https://img.shields.io/badge/Bootstrap-5-7952B3?logo=bootstrap&logoColor=white)](https://getbootstrap.com/)
[![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?logo=docker&logoColor=white)](https://docs.docker.com/compose/)
[![Poetry](https://img.shields.io/badge/Poetry-managed-60A5FA?logo=poetry&logoColor=white)](https://python-poetry.org/)

</div>

## About

Medistats is a small web app for keeping a personal health log. Sign in with your GitHub
account and record **blood pressure**, **oximetry**, **temperature**, **glucose**, and
**medication** — each entry timestamped and with an optional comment.

Every category has its own log table where past entries can be reviewed, edited, or deleted.
There is no third-party service in the loop: the app is a single Django container with its own
database, so the data lives wherever you deploy it.

## Built for

Medistats was built as the **Final Project** for the **Crew Member Candidates (Calon Kru)**
programme of the **Amateur Radio Club ITB, 2023**.

## Demo

<div align="center">
  <img src="assets/demo.gif" alt="Medistats demo" width="90%" />
</div>

## Screenshots

<table>
  <tr>
    <td width="50%"><img src="assets/screenshots/1.png" width="100%" alt="Logged-out state" /><br /><sub><b>Signed out</b> — sign in with GitHub to start logging</sub></td>
    <td width="50%"><img src="assets/screenshots/2.png" width="100%" alt="Blood pressure form" /><br /><sub><b>New entry</b> — systolic, diastolic, pulse and a comment</sub></td>
  </tr>
  <tr>
    <td width="50%"><img src="assets/screenshots/3.png" width="100%" alt="Blood pressure log" /><br /><sub><b>Log table</b> — every entry timestamped</sub></td>
    <td width="50%"><img src="assets/screenshots/4.png" width="100%" alt="Edit and delete actions" /><br /><sub><b>Edit &amp; delete</b> — per-entry actions</sub></td>
  </tr>
  <tr>
    <td width="50%"><img src="assets/screenshots/5.png" width="100%" alt="Oximetry form" /><br /><sub><b>Oximetry</b> — % SpO₂ and pulse</sub></td>
    <td width="50%"><img src="assets/screenshots/6.png" width="100%" alt="Temperature form" /><br /><sub><b>Temperature</b> — in °C</sub></td>
  </tr>
  <tr>
    <td width="50%"><img src="assets/screenshots/7.png" width="100%" alt="Glucose form" /><br /><sub><b>Glucose</b> — in mmol/L</sub></td>
    <td width="50%"><img src="assets/screenshots/8.png" width="100%" alt="Medication form" /><br /><sub><b>Medication</b> — medicine and dosage</sub></td>
  </tr>
</table>

## Tech stack

| Layer | Technology | Notes |
| --- | --- | --- |
| Backend | [Django 4.1](https://www.djangoproject.com/) (Python 3.11) | Single `medistats` app — server-rendered views, CSRF-protected writes |
| Auth | [social-auth-app-django](https://github.com/python-social-auth/social-app-django) | GitHub OAuth 2.0 sign-in |
| Data | SQLite (`psycopg2` ready for Postgres) | One row per user; entries stored as JSON per category with server-side UUIDs |
| Frontend | [Bootstrap 5](https://getbootstrap.com/) + vanilla JS | Vendored in `static/`, dark off-canvas sidebar, responsive down to mobile |
| Static files | [WhiteNoise](https://whitenoise.readthedocs.io/) | Compressed manifest storage, served straight from the app |
| Server | [Gunicorn](https://gunicorn.org/) | Started by `runserver.sh` |
| Dependencies | [Poetry](https://python-poetry.org/) | `pyproject.toml` + `poetry.lock` are the single source of truth |
| Deployment | Docker (multi-stage) + Compose | Slim runtime image, data on a named volume |

## Getting started

### With Docker Compose

```bash
git clone https://github.com/faizath/medistats.git
cd medistats
cp .env.example .env      # then fill in the values below
docker compose up --build
```

The app is served at <http://localhost:8080>, and the database persists in the
`medistats-data` volume.

### Locally with Poetry

Dependencies are managed with [Poetry](https://python-poetry.org/) — the Docker image builds
directly from `pyproject.toml` / `poetry.lock` (no `requirements.txt`).

```bash
poetry install
poetry run python manage.py migrate
poetry run python manage.py runserver
```

Add or change a dependency, then refresh the lock:

```bash
poetry add <package>
poetry lock
```

### Environment variables

| Variable | Purpose |
| --- | --- |
| `DJANGO_SECRET_KEY` | Django secret key — required in production |
| `DJANGO_DEBUG` | `True` for local development, leave unset/`False` otherwise |
| `DJANGO_DB_PATH` | SQLite file location (Compose points this at `/data/db.sqlite3`) |
| `DJANGO_SOCIAL_AUTH_GITHUB_KEY` | GitHub OAuth app client ID |
| `DJANGO_SOCIAL_AUTH_GITHUB_SECRET` | GitHub OAuth app client secret |
