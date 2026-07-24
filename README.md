# Medistats
Simple Hosted Medical Data Logging Tool

## Installation
Deployment through caprover
```
git clone https://github.com/faizath/medistats.git
cd medistats
caprover deploy -b master
```

Manual deployment
```
git clone https://github.com/faizath/medistats.git
cd medistats
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

## Development with Poetry
Dependencies are managed with [Poetry](https://python-poetry.org/). `pyproject.toml`
and `poetry.lock` are the single source of truth — the Docker image builds directly
with Poetry (no `requirements.txt`).

Install dependencies and run the app:
```
poetry install
poetry run python manage.py migrate
poetry run python manage.py runserver
```

Add or change a dependency, then refresh the lock:
```
poetry add <package>
poetry lock
```