#!/bin/sh

python manage.py migrate
python manage.py collectstatic --noinput
gunicorn medistats.wsgi --bind=0.0.0.0:80