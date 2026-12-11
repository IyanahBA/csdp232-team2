# Flower Business Co. (Team 2)

Online shop for exotic flowers and seeds, built with Flask from our project proposal.
Two separate interfaces:

| Interface | URL | Who |
|---|---|---|
| **Customer shop**: browse, search, cart, checkout, contact form | `/` | everyone |
| **Admin panel**: dashboard, products (add/edit/hide/delete, stock), orders (status), messages | `/admin` | shop staff (login) |

## Run it
```
python -m venv .venv
.venv\Scripts\activate          (Windows)   |   source .venv/bin/activate   (Mac)
pip install -r requirements.txt
python app.py                   then open http://127.0.0.1:5000
python check_team.py            goal: 4 / 4
```
Admin login in development: `admin` / `admin123` at http://127.0.0.1:5000/admin

## Before putting it online
Set these environment variables (never commit them):
```
SECRET_KEY=<long random string>
ADMIN_USERNAME=<your username>
ADMIN_PASSWORD=<a strong password>
PROTECT_ENTRIES=1        # makes /entries admin-only (it is open for the class check)
HTTPS=1                  # when served over HTTPS
```
Run with a production server (e.g. `gunicorn app:app`), not `python app.py`.

## Files
- `app.py` customer routes, checkout, contact form (`/submit`, `/entries`)
- `admin.py` admin routes (login, products, orders, messages)
- `store.py` products and orders saved as JSON in `data/`
- `models.py` contact-form storage (supplied)
- `templates/` customer pages; `templates/admin/` admin pages
- `static/` css and js. Cart is stored in the browser; the server re-checks prices and stock at checkout.
- `data/products.json` starting catalog (placeholder prices, edit in the admin panel)

## Not built yet
Online payment (orders are paid by email arrangement), product photos (colour swatches are used), customer accounts, care-guide page, launch discount.
