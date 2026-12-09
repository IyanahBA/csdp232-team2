# Flower Business Co. — Final project report (review draft)

**CSDP 232 · Internet Programming · Fall 2026 · Team 2**  
University of Maryland Eastern Shore  
Iyanah Black-Arthur, Jeremy Coleman, Misael Ramos Amaya, Standley Saintlegerrock (as listed in the presentation)

## 1. Project objective

Flower Business Co. was proposed as an online store for rare and exotic flowers and seeds. The presentation identifies gardeners, landscapers, event planners, collectors, gift givers and online shoppers as potential customers. The classroom implementation demonstrates the website and simulated order process; it is not an operating shipping or payment business.

## 2. Original team implementation

The original repository contains HTML pages for Home, Catalog, Product Detail and About, a shared stylesheet, and a Python Flask backend with templates for an order form, confirmation and saved entries. Team Activity 5 describes saving submitted form data to `data/entries.json` and rendering saved entries. The proposal includes desktop and mobile wireframes; the second presentation contains a use-case diagram on slide 7.

## 3. Separate manager-mode demonstration

The `flowerbusiness-upgrade/` directory contains an AI-assisted extension of the original application. It is separate from the original team implementation and must not be represented as independently completed coursework. Its inclusion in graded work is subject to the instructor's course requirements.

The extension renders the catalog dynamically from SQLite, provides product-specific detail pages and validates the selected flower, quantity, customer name and email on the server. Order totals are calculated from stored prices, not customer-supplied totals. The footer provides a staff login; a single manager account can add flowers, change their visibility and review simulated orders. There is no edit-price action for existing products.

The sample catalog begins with Blue Java Orchid ($65), Crimson Pitcher Plant ($85) and Golden Bird of Paradise ($50). Names and species are fictional classroom catalog content, not verified botanical information.

## 4. Architecture and storage

HTML/CSS and Jinja templates form the presentation layer. Flask handles HTTP routing, validation and sessions. `models.py` manages SQLite flower records and settings and saves orders to JSON. The Railway deployment uses Gunicorn with one worker and four threads and a persistent volume at `/data`. This keeps files across ordinary application restarts. See [System architecture](SYSTEM-ARCHITECTURE.md), [User flow](USER-FLOW.md) and [Data model](DATA-MODEL.md).

## 5. Security and testing

The extension uses hashed manager passwords, session-based authorization, CSRF tokens on POST requests, server-side validation, and secure cookies when configured for HTTPS. Staff routes redirect unauthenticated requests to sign-in. Data files and real credentials must not be committed. This remains a classroom demonstration, not a security-audited production system.

On December 9, 2026, local checks against the cloud-ready source passed for catalog seeding, adding a flower, changing visibility, reinitialization persistence, settings persistence, JSON order save/read and Python syntax. The full Flask integration suite could not be run in the documentation environment because Flask was unavailable. See [Testing](TESTING.md) for the remaining manual and automated verification steps.

## 6. Outcomes and limitations

The original business concept and website are documented in the team's presentation. The separate demonstration extends the catalog and order workflow with authenticated management and cloud deployment. Railway previously reported a successful deployment and the login page was observed in the browser; on the latest recorded check the service was sleeping due to inactivity. Current public availability and restart persistence require a fresh check.

Shipping notifications, growing guides, customer reviews, seed scheduling, bulk discounts, inventory tracking and real payments are not implemented in this demonstration. The presentation identifies several of these as future plans. No claim of actual sales, customer adoption or supplier operations is made.

## 7. Project references

- [Original project and presentation files](https://github.com/IyanahBA/csdp232-team2)
- [Upgrade branch](https://github.com/IyanahBA/csdp232-team2/tree/flowerbusiness-upgrade/flowerbusiness-upgrade)
- [Demonstration website](https://flowerbusiness-production.up.railway.app)
- Original repository: `backend/README.md`, `backend/app.py`, `01_presentation/Flower_Business_Co_slides2.pptx`, `01_presentation/flower business proposal.pptx`.
- Extension: `app.py`, `models.py`, `cloud_start.py`, `test_manager.py`, `CLOUD-DEPLOY.md` (in `flowerbusiness-upgrade/`).

**Review before submission:** team members should confirm the description, contributions, test evidence and scope against the course requirements. This report is a review draft, not a signed team statement.
