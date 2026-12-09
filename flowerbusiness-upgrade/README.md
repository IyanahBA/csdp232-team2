# Flower Business Co. — independent manager-mode prototype

This separate copy of the classroom project is for learning and demonstration. The original Team Activity 5 explicitly restricts AI assistance to TODO 1–2; this expanded prototype is AI-assisted and should not be submitted as coursework without instructor permission. No original repository files were modified.

## Windows setup

1. Extract the ZIP into Downloads (keep it separate from the original).
2. Open the extracted `FlowerBusiness-manager/backend` folder in PowerShell.
3. `python -m pip install -r requirements.txt`
4. `python app.py init-manager` — enter your own password twice (at least 12 characters). Username is `manager`.
5. `python app.py` — visit http://127.0.0.1:5000 and use Staff login or http://127.0.0.1:5000/staff/login.
6. Add a flower in the dashboard. Visit Catalog, detail page and Order to see the new item. Hide or publish it as needed.

SQLite stores flowers, password hash and local session secret in `data/shop.sqlite3`. JSON orders are saved in `data/entries.json` using the original entry format plus order ID and prices. To bring in existing orders, copy the original backend's `data/entries.json` into the new backend's `data` folder before starting. Do not copy it to a public repository. Passwords are not stored in plaintext. Staff routes and the original `/entries` path are protected; POST forms use session CSRF tokens. No default password. The server binds only to localhost. Run `python app.py init-manager` and restart to reset the password and invalidate sessions when using the default local secret.

## Scope and limitations

One manager account; add flowers, hide/publish, review orders. No real payments, real inventory quantities, image upload, staff account provisioning, or public deployment. Price and availability are validated on the server, and orders store the server-calculated total. JSON order writes are protected within a single local server process; this is not a production multi-worker system. For public deployment add HTTPS, secure secrets, login throttling, multi-user access controls, database-backed order transactions, backups, and a production server. Product names and species come from the original fictional team catalog, not independently verified botanical claims. The original `check_team.py` expects anonymous `/entries` and generic order submissions; those checks are intentionally incompatible with the secured prototype. Run `python test_manager.py` instead.
