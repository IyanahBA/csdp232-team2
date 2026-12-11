# Flower Business Co.

**CSDP 232 | Internet Programming | Team 2**

## Live Website

[Visit Flower Business Co.](https://flowerbusiness-production.up.railway.app)

## Project Overview

Flower Business Co. is a web application designed for a business specializing in rare and exotic plants. Customers can browse flowers, view product information and place simulated orders through a responsive website.

## Customer Features

- Responsive homepage and navigation
- Dynamic flower catalog
- Individual product detail pages
- Customer order form
- Automatic order total calculations
- Order confirmation page
- Mobile-friendly interface

## Staff Management

The website includes a private staff dashboard accessible through the staff login located in the footer.

Authorized staff members can:

- Add new flowers to the catalog
- Set flower names, descriptions and prices
- Manage flower availability
- Publish and hide products
- Review submitted customer orders

Catalog changes are reflected automatically on the customer-facing website.

## Technology Stack

| Technology | Purpose |
|---|---|
| HTML5 | Website structure |
| CSS3 | Responsive design and styling |
| Python | Backend programming |
| Flask | Server-side routing and processing |
| Jinja2 | Dynamic HTML templates |
| SQLite | Persistent catalog and staff data |
| JSON | Customer order storage |
| Railway | Cloud deployment |
| GitHub | Version control and collaboration |

## Backend Functionality

The Flask backend handles customer requests, validates order submissions, calculates order totals and manages application data.

Staff authentication protects administrative routes and restricts catalog management to authorized users.

## Security Features

- Password hashing
- Session-based authentication
- Protected staff routes
- Server-side form validation
- CSRF protection
- Environment-based credential configuration
- HTTPS cloud hosting

## Local Installation

Run the following commands from the application directory:

    python -m pip install -r requirements.txt
    python app.py init-manager
    python app.py

Open http://127.0.0.1:5000 in your browser.

## Cloud Deployment

The application is deployed on Railway with persistent storage. Customers and staff can access the website remotely without installing additional software.

## Testing

Run the included backend test suite:

    python test_manager.py

## Project Scope

Flower Business Co. demonstrates responsive web design, server-side programming, dynamic content management, authentication and persistent data storage.

Customers can browse flowers and place simulated orders, while authorized staff can manage the catalog through a private dashboard.

The application is deployed on Railway and accessible through a public website. No real payments are processed.

---

**University of Maryland Eastern Shore**

CSDP 232 | Fall 2026 | Team 2
