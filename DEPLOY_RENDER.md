# BCS Ghaziabad — Render deployment

Render Web Service settings:
- Region: Singapore
- Root Directory: blank
- Build Command: `bash build.sh`
- Start Command: `gunicorn bcs_site.wsgi:application`

Required environment variables:
- `SECRET_KEY` — generate in Render
- `DEBUG` — `False`
- `DATABASE_URL` — Render PostgreSQL Internal Database URL
- `ALLOWED_HOSTS` — `bcs-ghaziabad.onrender.com` (add `www.bcsghaziabad.com` later)

Do not commit `db.sqlite3`, `.env`, `.venv`, or local media.
