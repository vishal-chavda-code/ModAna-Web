# Future work

Planned upgrades that are intentionally **not yet wired** into the skeleton, with the path-of-least-resistance for each so they can be picked up without re-thinking.

---

## 1. Database upgrade — SQLite → Postgres

SQLite is fine for local development but should not be the prod database. Django's ORM is database-agnostic, so the swap is mostly a settings change — no app code touches.

### What to change

**`requirements.txt`** — add the driver and a parser:
```
psycopg[binary]>=3.1
dj-database-url>=2.1
```

**`modana/settings.py`** — replace the `DATABASES` block:
```python
import dj_database_url

DATABASES = {
    "default": dj_database_url.config(
        default=f"sqlite:///{BASE_DIR}/db.sqlite3",
        conn_max_age=600,
    )
}
```
This keeps SQLite as the fallback when no env var is set (so local dev stays frictionless), but flips to Postgres the moment `DATABASE_URL` is present.

**`.env.example`** — add the (commented) line:
```
# DATABASE_URL=postgres://USER:PASSWORD@HOST:5432/modana_db
```

### Per-device workflow once enabled

- Local dev device: leave `DATABASE_URL` unset → uses SQLite, zero setup.
- Prod device: set `DATABASE_URL=postgres://...` in `.env` → uses Postgres.
- Run `python manage.py migrate` on each device after switching — Django regenerates the schema in the new dialect.

### Watch-outs

- SQLite-specific data (e.g. ad-hoc test rows) does **not** migrate to Postgres automatically. If real data exists on either side, use `dumpdata` / `loaddata` or `pg_dump` rather than relying on migrate.
- Postgres is stricter about types (e.g. it enforces foreign-key types). If models grow over time, run `migrate` against Postgres regularly to catch dialect-specific issues early.

---

## 2. UAT vs prod environment separation

Currently there is one `settings.py` and the site behaves the same wherever it runs. To validate changes in UAT and then promote to prod:

### Recommended pattern (lightest)

Add `DJANGO_ENV=uat` (default) or `DJANGO_ENV=prod` to `.env`, and branch a few lines in `settings.py`:

```python
DJANGO_ENV = os.environ.get("DJANGO_ENV", "uat")

if DJANGO_ENV == "prod":
    DEBUG = False
    SECURE_SSL_REDIRECT = True
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True
    SECURE_HSTS_SECONDS = 31536000
    EMAIL_BACKEND = "django.core.mail.backends.smtp.EmailBackend"
```

Combined with a git-branch convention:
- `dev` branch = work / UAT device
- `main` branch = prod device
- "Promote to prod" = merge `dev` → `main`, pull on prod, restart

This pairs naturally with the Postgres swap: UAT device leaves `DATABASE_URL` unset (SQLite), prod device sets it (Postgres).

### Heavier alternative

Convert `modana/settings.py` into a package with `base.py`, `uat.py`, `prod.py` modules and select via `DJANGO_SETTINGS_MODULE`. More structured but adds files to navigate when filling in details on a new device.

---

## 3. Production hosting scaffolding

Currently a local-dev-only skeleton. To deploy somewhere:

- Add `gunicorn` to `requirements.txt` (or `uvicorn` for ASGI).
- Add `whitenoise` for serving static files without nginx.
- Add a `Procfile` (Heroku/Railway) or `Dockerfile` (Fly/Render/AWS).
- Run `python manage.py collectstatic` as part of the deploy.
- Set `DEBUG=0`, real `ALLOWED_HOSTS`, and a strong `SECRET_KEY` in the prod `.env`.

Choose a target first — the boilerplate differs slightly per platform.

---

## 4. Other nice-to-haves (not blocking anything)

- A handful of `pages/tests.py` smoke tests so CI can catch broken templates / URL regressions.
- A `Makefile` (or `tasks.py` with `invoke`) to wrap the common commands (`make run`, `make migrate`, `make freeze`).
- An admin user setup script for first-boot (`createsuperuser` non-interactively from env vars).
- Favicon + OG image in `static/`.
