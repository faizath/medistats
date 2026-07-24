# ---- Builder: resolve & install deps with Poetry into /usr/src/app/.venv ----
FROM python:3.11-slim-bookworm AS builder

ENV POETRY_VERSION=2.4.1 \
    POETRY_VIRTUALENVS_IN_PROJECT=1 \
    POETRY_NO_INTERACTION=1 \
    PYTHON_KEYRING_BACKEND=keyring.backends.null.Keyring \
    PIP_NO_CACHE_DIR=1

# Build toolchain for any dep without a prebuilt wheel (psycopg2/cffi/etc.)
RUN apt-get update \
    && apt-get install -y --no-install-recommends build-essential libpq-dev libffi-dev \
    && rm -rf /var/lib/apt/lists/*

RUN pip install "poetry==${POETRY_VERSION}"

WORKDIR /usr/src/app
COPY pyproject.toml poetry.lock ./
RUN poetry install --only main --no-root

# ---- Runtime: copy the .venv + app, install runtime shared libs, run ----
FROM python:3.11-slim-bookworm AS runtime

ENV PATH="/usr/src/app/.venv/bin:$PATH" \
    PYTHONUNBUFFERED=1

RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        libpq5 gettext \
        libcairo2 libpango-1.0-0 libpangocairo-1.0-0 libgdk-pixbuf-2.0-0 shared-mime-info \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /usr/src/app
COPY --from=builder /usr/src/app/.venv /usr/src/app/.venv
COPY . /usr/src/app

EXPOSE 80
CMD ["sh", "./runserver.sh"]
