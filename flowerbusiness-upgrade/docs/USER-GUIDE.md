# User guide — Flower Business Co. manager-mode demonstration

Website: https://flowerbusiness-production.up.railway.app

## Customers

1. Open the homepage and choose **Catalog**.
2. Select a flower to see the available product details and price.
3. Open **Order**, select an available flower and quantity, and enter fictional customer information for the classroom demonstration.
4. Submit the form. A confirmation displays the server-calculated total.

No payments or shipping requests are processed.

## Staff

1. Select **Staff login** in the footer.
2. Enter the configured username `manager` and the private manager password.
3. Use the dashboard to add a flower with its name, species, description and price.
4. Use the visibility control to hide or publish flowers. Hidden flowers cannot be ordered.
5. Open the staff order list to review submitted demonstration orders.
6. Sign out when finished.

## Local setup

From the `flowerbusiness-upgrade/` application directory:

```powershell
python -m pip install -r requirements.txt
python app.py init-manager
python app.py
```

Visit http://127.0.0.1:5000. Set a private manager password during initialization. For cloud configuration see `../CLOUD-DEPLOY.md`. Do not include a password or real customer information in the repository.
