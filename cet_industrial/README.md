# CET Industrial Ltd — Website

Demo site for CET Industrial Ltd, Ruiru, Nairobi.

## Quick Start (Local Development)

```bash
# 1. Clone / unzip project
cd cet_industrial

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Copy env file
cp .env.example .env
# Edit .env and set SECRET_KEY to a random string

# 5. Run migrations
python manage.py migrate

# 6. Create superuser (for admin)
python manage.py createsuperuser

# 7. Run server
python manage.py runserver
```

Visit: http://127.0.0.1:8000

Admin panel: http://127.0.0.1:8000/admin

## Pages
- `/` — Home
- `/about/` — About Us
- `/services/` — Services
- `/products/` — Parts Catalogue
- `/projects/` — Case Studies
- `/contact/` — Contact Form

## Deployment (Render)
Push to GitHub, connect repo on Render, set env vars from `.env.example`.
The `render.yaml` handles build + start commands automatically.
