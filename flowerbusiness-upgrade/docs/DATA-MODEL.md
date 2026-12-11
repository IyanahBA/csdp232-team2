# Data model — manager-mode demonstration

## SQLite tables

```mermaid
erDiagram
    FLOWERS {
        integer id PK
        text name UK
        text species
        text description
        integer price_cents
        integer active
    }
    SETTINGS {
        text key PK
        text value
    }
    ORDER_JSON {
        string order_id
        string name
        string email
        string flower
        integer flower_id
        integer quantity
        string unit_price
        string total
        string submitted
    }
    FLOWERS ||..o{ ORDER_JSON : "logical flower_id reference"
```

`ORDER_JSON` is shown for documentation only: it is not a SQLite table and has no enforced foreign key. The relationship is logical, implemented in application code.

- `flowers.name` is unique (case-insensitive); `price_cents` must be positive; `active` is 0 or 1.
- `settings` stores initialization state, a session secret and the hashed manager password. Do not publish actual settings values.
- `entries.json` contains order records, including a snapshot of the flower name, unit price and total. `submitted` is a UTC ISO timestamp.
- In Railway, both `shop.sqlite3` and `entries.json` are stored on `/data`. Locally, they are under `data/` by default.

Example fictional order (illustrative only):

```json
{"order_id":"EXAMPLE","name":"Demo Customer","email":"demo@example.com","flower":"Blue Java Orchid","flower_id":1,"quantity":2,"unit_price":"$65.00","total":"$130.00","submitted":"2026-12-09T16:00:00+00:00"}
```
