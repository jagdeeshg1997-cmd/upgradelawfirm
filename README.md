# Upgrade Law Firm website

Static website for **Upgrade Law Firm** (www.upgradelawfirm.in). Plain HTML, CSS and JavaScript; no build step is needed to host it.

## Structure
- `*.html` — the six pages (home, about, services, team, land legal opinion, contact)
- `assets/` — CSS, JavaScript and images (team photos go in `assets/img/team/`, see the README there)
- `.htaccess` — HTTPS + www redirect, caching, and blocks `tools/` and `docs/` from the web
- `robots.txt`, `sitemap.xml` — search engine files
- `tools/build.py` — regenerates the HTML pages (`python3 tools/build.py`). Edit contact details, team and services at the top of this file
- `docs/TRACKING.md` — how website button tracking can feed a future CRM

## Deploying on Hostinger
Hostinger hPanel → Websites → Manage → Advanced → **GIT**: add this repository, branch `main`, install path empty (public_html), then **Deploy**. Turn on auto-deployment to publish every push.

Designed and developed by [Webapp Studio](https://www.webappstudio.in).
