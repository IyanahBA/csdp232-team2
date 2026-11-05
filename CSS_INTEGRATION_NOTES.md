# Petaldrop — Group 2 styling handoff

**Styling by Standley • CSDP 232 • Team 2**

This is the team's existing project with an improved **shared `style.css`**. The existing descriptions, prices, and product choices have been kept. No one else's pages were deleted. All the original blueprint photos remain in the repository folder.

## What changed

- `style.css`: One responsive stylesheet for the four existing pages, with reusable styles for Order, Confirmation and Contact when those pages arrive.
- `home.html`: Petaldrop branding, mobile viewport, accessible main content, navigation highlight, featured-flower grid and a clearer call to action. Existing two featured flowers remain unchanged.
- `about.html`: Petaldrop branding, viewport and accessible layout. Mentions of plants in the shop description were changed to flowers.
- `catalog.html`: Petaldrop branding, viewport, accessible main content, and a 3-column desktop / 1-column phone card grid.
- `detail.html`: Petaldrop branding, viewport, accessible structure and improved action-link styling. The original `order.html` target is unchanged.

### Style overview

- **Forest green:** `--green` for buttons and headings
- **Warm yellow:** `--yellow` for hero
- **Muted red:** `--red` for accents and primary flower CTA
- **Cream:** `--cream` page background

Read CSS sections **1–12**, which have headings explaining what each group of rules controls.

## Important items the team still needs to finish

1. **Missing pages:** `order.html`, the confirmation page, and `contact.html` were not in the ZIP. Iyanah is assigned these. The current Detail page already links to `order.html`, so that link will be broken until she adds it.
2. **Flower-only scope:** Catalog currently includes **Crimson Pitcher Plant**, which is a carnivorous plant, not a cut flower. Confirm a replacement with Miseal if Petaldrop is flowers-only.
3. **Page consistency:** The Catalog cards all currently link to `detail.html`, whose content describes only Blue Java Orchid. Miseal can make individual detail pages or have the detail page load product-specific data later.
4. **Product images:** The catalog presently contains text cards. The CSS displays temporary decorative flower symbols until the team supplies flower photos with descriptive `alt` text.
5. **Three home items:** The blueprint requires three preview items, but `home.html` currently has two. Jermey should add a third featured flower.
6. **Navigation:** The original shared header lists only Home, Catalog and About. Add the Contact navigation link **after** Iyanah adds `contact.html`.
7. **Action-page flow:** The home page CTA currently opens the Catalog. The worksheet requires a complete path to the Order form and then Confirmation. Test the full flow once the remaining pages are added.
8. **Sample data:** Follow the course rule: no real payments or real personal information. Booking and orders must be simulated.

## For the other team members: connect to the shared CSS

Every HTML page needs this inside `<head>`:

```html
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="stylesheet" href="style.css">
```

Use the existing `.product-card`, `.btn`, `.order-btn`, `.container` classes, or adopt the form classes in `style.css`:

```html
<main class="container" id="main-content">
  <form class="form-card">
    <div class="form-group">
      <label for="pickup">Pickup date</label>
      <input id="pickup" name="pickup" type="date" required>
    </div>
    <button class="order-btn" type="submit">Place Demo Order</button>
  </form>
</main>
```

This is **a styling example only**, not a working order-processing system. Validation and confirmation need real class-project logic.

For the confirmation page, use `.confirmation`, `.confirmation-icon`, and `.order-summary`.

## How to update GitHub safely

This ZIP is a local copy; changes have **not** been pushed to GitHub.

- Make a new branch such as `standley/petaldrop-styles` from `main`.
- Add or update only the 5 modified website files (`style.css` and four HTML files) and this notes file. Do not delete the existing `IMG_*.jpeg` blueprint photos.
- Create a pull request so teammates can review the changes before merging.
- If another member has edited any of these files since this ZIP was downloaded, compare the changes and resolve any conflicts before merging.

Suggested commit message: `Style Petaldrop pages and improve mobile layout`
