# MODANA

A portable Django site skeleton with a corporate-green design language, built so it can be cloned to a new device and made functional in five commands.

For the file tree, see [STRUCTURE.md](STRUCTURE.md). For the planned upgrade path (Postgres, UAT/prod, etc.), see [FUTURE.md](FUTURE.md).

---

## Webpage structure

The site has two zones of navigation: **pills** in the top bar (cross-cutting actions) and a **sidebar** (the primary tab navigation).

### Top bar
| Location | Element | Route | Purpose |
|----------|---------|-------|---------|
| Left | `MODANA` wordmark | `/` | Click to return home |
| Right | Pill: **Send a message** | `/contact/` | Intake form, emails to `CONTACT_EMAIL` |
| Right | Pill: **About Us** | `/about/` | Static "about" page |

### Left sidebar (primary navigation)
| Label | Route | Template | Purpose |
|-------|-------|----------|---------|
| Tab 1 | `/tab-1/` | `templates/pages/tab1.html` | Placeholder content section |
| Tab 2 | `/tab-2/` | `templates/pages/tab2.html` | Placeholder content section |
| Tab 3 | `/tab-3/` | `templates/pages/tab3.html` | Placeholder content section |
| Tools | `/tools/` | `templates/pages/tools.html` | Index of utility tools (3 placeholder cards) |

### Hidden / supporting routes
| Route | Purpose |
|-------|---------|
| `/contact/thanks/` | Post-submission "thank you" page |
| `/admin/` | Django admin (default, available if you create a superuser) |
| `/static/css/site.css` | Site stylesheet (all design tokens live here) |

### Active-state behaviour
- The current sidebar tab gets a gold left-border + darker background.
- The current pill (if you're on `/contact/` or `/about/`) gets a gold background.
- The wordmark always points home.

### How content is rendered
Every page extends `templates/base.html`, which provides the topbar / sidebar / footer chrome. Each page template only needs a `{% block title %}` and a `{% block content %}`. To add a new page:
1. Add a view in `pages/views.py`.
2. Wire a `path(...)` in `pages/urls.py`.
3. Drop a template in `templates/pages/`.

---

## Setup (porting to a new device)

```powershell
git clone https://github.com/vishal-chavda-code/ModAna-Web.git ModAna
cd ModAna
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env       # edit .env with real values
python manage.py migrate
python manage.py runserver
```

Then visit `http://127.0.0.1:8000`.

The only file that genuinely needs editing per-device is `.env`. Everything else is in git.

---

## Customising the look

All colours, fonts, and spacing tokens live at the top of `static/css/site.css` as CSS variables. Change `--green-700` in one place and the whole palette shifts. No build step.

```css
:root {
    --green-900: #0f3d2e;   /* deep forest — top bar, sidebar */
    --green-700: #1f6f54;   /* primary action, links */
    --gold:      #b08a3e;   /* active-state accent */
    /* ... */
}
```

---

## Contact form

In dev (the default), the contact form's email payload prints to the `runserver` terminal — no SMTP credentials needed. To go live with real email:
1. Uncomment the SMTP block in `modana/settings.py`.
2. Fill `EMAIL_HOST`, `EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD` etc. in `.env`.
3. Set `CONTACT_EMAIL` in `.env` to the real recipient.
