# File structure

```
ModAna/
├── manage.py                       # Django CLI entrypoint
├── requirements.txt                # pip dependencies (Django, python-dotenv)
├── .env.example                    # committed config template — copy to .env per device
├── .env                            # GITIGNORED — real values per device
├── .gitignore                      # excludes .venv, .env, db.sqlite3, __pycache__, etc.
├── db.sqlite3                      # GITIGNORED — local SQLite DB (created on first migrate)
├── README.md                       # webpage structure + setup
├── STRUCTURE.md                    # this file
├── FUTURE.md                       # planned upgrades (Postgres, UAT/prod, etc.)
│
├── modana/                         # Django project package — config, no app code
│   ├── __init__.py
│   ├── settings.py                 # all settings (SECRET_KEY, DEBUG, EMAIL, DATABASES) read from .env
│   ├── urls.py                     # root URL conf — delegates to pages/urls.py
│   ├── wsgi.py                     # WSGI entrypoint (used by gunicorn/uWSGI in prod)
│   └── asgi.py                     # ASGI entrypoint (async-capable; not used yet)
│
├── pages/                          # the single Django app — all page logic lives here
│   ├── __init__.py
│   ├── apps.py                     # AppConfig boilerplate
│   ├── views.py                    # 8 view functions: home, tab1-3, tools, about, contact, contact_success
│   ├── urls.py                     # URL routes for all 8 views
│   ├── forms.py                    # ContactForm (name, email, subject, message)
│   └── migrations/
│       └── __init__.py             # no app models yet, so no migration files
│
├── templates/                      # all HTML templates (project-level, not app-level)
│   ├── base.html                   # topbar + sidebar + content slot + footer; every page extends this
│   └── pages/
│       ├── home.html               # /
│       ├── tab1.html               # /tab-1/
│       ├── tab2.html               # /tab-2/
│       ├── tab3.html               # /tab-3/
│       ├── tools.html              # /tools/  (3-card grid placeholder)
│       ├── about.html              # /about/
│       ├── contact.html            # /contact/  (intake form)
│       └── contact_success.html    # /contact/thanks/
│
└── static/                         # static assets served by Django in dev
    └── css/
        └── site.css                # ALL design tokens + layout + components in one file
```

## Where to make changes

| Goal | Edit |
|------|------|
| Change colours / fonts / spacing | `static/css/site.css` (top of file: CSS variables) |
| Rename a tab (e.g. "Tab 1" → "Reports") | `templates/base.html` (sidebar label), and optionally rename the URL in `pages/urls.py` |
| Add a new page | new view in `pages/views.py` + path in `pages/urls.py` + template in `templates/pages/` |
| Change where the contact form sends email | `CONTACT_EMAIL` in `.env` |
| Switch from console emails to real SMTP | uncomment SMTP block in `modana/settings.py` and set `EMAIL_*` in `.env` |
| Change the wordmark text | `templates/base.html` |
| Add Python dependencies | `requirements.txt` then `pip install -r requirements.txt` |

## What's gitignored vs committed

**Committed** (goes between devices via git):
- All Python source, templates, CSS
- `.env.example`, `.gitignore`, `requirements.txt`, READMEs

**Gitignored** (created or filled in per device):
- `.venv/` — virtualenv (recreated by `python -m venv .venv`)
- `.env` — real config values (copied from `.env.example`, then edited)
- `db.sqlite3` — local database (recreated by `python manage.py migrate`)
- `__pycache__/`, `*.pyc` — Python bytecode
- `staticfiles/` — only relevant in production (`collectstatic` output)
