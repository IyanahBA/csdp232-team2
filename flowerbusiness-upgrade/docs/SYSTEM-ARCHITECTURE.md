# System architecture — manager-mode demonstration

```mermaid
flowchart TD
    C[Customer browser] -->|HTTPS| G[Railway / Gunicorn]
    S[Staff browser] -->|HTTPS| G
    G --> F[Flask routes and session checks]
    F --> T[Jinja templates and shared CSS]
    F --> M[models.py]
    M --> D[(SQLite shop.sqlite3)]
    M --> J[(JSON entries.json)]
    D --- V[Persistent volume /data]
    J --- V
```

| Layer | Implementation |
|---|---|
| Interface | HTML/Jinja templates and shared `static/css/style.css` |
| Application | `app.py`: public routes, form processing, staff authentication and catalog management |
| Data access | `models.py`: SQLite queries and atomic JSON file replacement |
| Hosting | Docker, `cloud_start.py`, Gunicorn single worker, Railway health check `/health` |

The persistent volume stores the SQLite database and order file. The browser does not connect directly to these files. This diagram describes the separate upgrade, not the original Team Activity 5 backend.
