# User flows — manager-mode demonstration

## Customer

```mermaid
flowchart TD
    H[Home] --> C[Catalog]
    C --> D[Flower detail]
    D --> O[Order form]
    C --> O
    O --> V{Valid submission?}
    V -->|No| O
    V -->|Yes| S[Calculate total and save order]
    S --> K[Confirmation]
```

Public routes include `/`, `/catalog.html`, `/about.html`, `/detail.html?id=...` and `/order.html`. `POST /submit` validates the customer name, email, available flower and quantity (1–100), then calculates and stores the order total.

## Staff

```mermaid
flowchart TD
    L[Footer Staff login] --> A{Valid credentials?}
    A -->|No| L
    A -->|Yes| D[Manager dashboard]
    D --> N[Add flower]
    D --> P[Hide or publish flower]
    D --> R[Review orders]
    N --> V[Validate and save catalog data]
    P --> V
    V --> D
    R --> D
    D --> X[Sign out]
    X --> H[Home]
```

Staff routes require a manager session. POST requests also require a valid CSRF token. The current manager interface adds products and controls visibility; it does not edit existing product fields or delete products.
