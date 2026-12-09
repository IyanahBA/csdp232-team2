# Testing and verification

## Recorded checks — December 9, 2026

These checks ran locally against `FlowerBusiness-cloud-ready(1).zip` with temporary storage, without writing real customer orders or modifying the deployed application.

| Check | Result |
|---|---|
| Initial catalog contains three flowers | PASS |
| Add a flower and read stored price | PASS |
| Hide flower and exclude from active lookup | PASS |
| Republish flower | PASS |
| Reinitialize without losing added catalog data | PASS |
| Persist settings across initialization | PASS |
| Save and read a fictional JSON order | PASS |
| Parse Python source files | PASS |
| Complete Flask integration suite | NOT RUN — Flask unavailable in documentation environment |
| Public-site retest and cloud restart persistence | NOT RUN |

## Run the automated suite

From `flowerbusiness-upgrade/` with Python installed:

```powershell
python -m pip install -r requirements.txt
python test_manager.py
```

The included test suite uses temporary storage and checks unauthorized access, missing CSRF tokens, incorrect/correct login, new and duplicate flowers, invalid pricing, dynamic catalog and detail views, order validation, server-calculated total, order visibility, hidden flowers and logout. Record the actual result here after running it.

## Manual demonstration checklist (pending)

- [ ] Open the homepage and catalog on desktop and mobile.
- [ ] View each product's detail page.
- [ ] Submit a fictional order and verify the displayed total and confirmation.
- [ ] Confirm logged-out users cannot access `/staff` or `/entries`.
- [ ] Sign in using privately configured manager credentials.
- [ ] Add a clearly labeled sample flower, hide it and republish it.
- [ ] Verify the sample appears in the public catalog only when published.
- [ ] Sign out and verify staff routes are protected again.
- [ ] Verify persistence after an authorized restart, using fictional data only.

Railway previously reported deployment success, but the latest recorded status was SLEEPING. Do not treat a successful infrastructure deployment as a complete application test. Do not publish credentials or screenshots containing private customer data.
