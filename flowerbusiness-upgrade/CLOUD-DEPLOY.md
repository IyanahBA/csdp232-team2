# Flower Business Co. — Railway deployment

This is a separate cloud-ready version of the manager prototype. It does not modify the class team repository. It starts with the three sample flowers, not your local customer orders or manager password.

1. Create a Railway project and one service using this directory as the source (a private GitHub repository or Railway CLI upload). Use the Dockerfile and railway.toml in this directory.
2. Attach a persistent volume at `/data` to the service. Use a single replica. The app refuses to start if Railway does not provide its volume mount path.
3. In the service Variables tab, privately set `FLOWER_MANAGER_PASSWORD` to a unique password of at least 12 characters. Do not put it in Git, the ZIP or chat. The first startup hashes it into the volume database. After successful initialization, remove the variable; the saved hash remains. Do not use real customer details in this class demo.
4. Deploy and generate a public domain under Settings → Networking. The app listens on Railway's PORT and uses secure cookies and Gunicorn. Health check: `/health`.
5. Visit the public catalog and footer Staff login. Sign in as `manager` using the password you configured. Add a sample flower, log out and confirm it appears in the catalog. Redeploy and confirm the sample flower still exists. Verify unauthenticated requests to `/staff/orders` redirect to login. Use fictional order data only.

Storage: `shop.sqlite3` and `entries.json` are both on the persistent volume. A single Gunicorn worker avoids cross-process JSON write races. Back up the volume before deleting the service. Changing the initial password variable does not reset an existing password. No paid plan has been selected. Confirm the actual hosting charges before upgrading.

This package has not been deployed or tested against a real Railway service. Verify course permission before submitting the expanded prototype.
