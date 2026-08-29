#!/usr/bin/env bash
set -e
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python manage.py collectstatic --noinput
python manage.py migrate --noinput

# Optional one-time Render admin bootstrap. No-op unless ADMIN_PASSWORD is set.
python manage.py bootstrap_admin
