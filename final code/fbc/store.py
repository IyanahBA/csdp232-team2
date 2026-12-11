"""Products and orders, saved as JSON in data/. Supplied models.py still handles contact-form entries."""
import json, os, re, tempfile, threading
from datetime import datetime
from decimal import Decimal

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.environ.get("FBC_DATA_DIR", os.path.join(HERE, "data"))
P_FILE, O_FILE = os.path.join(DATA, "products.json"), os.path.join(DATA, "orders.json")
STATUSES = ["new", "packed", "shipped", "delivered", "cancelled"]
SHIPPING, FREE_OVER = 6.00, 60.00          # flat shipping, free above this subtotal
_lock = threading.RLock()


def _read(path):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []


def _write(path, data):
    os.makedirs(DATA, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=DATA)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
    os.replace(tmp, path)


def shipping(subtotal):
    return 0.0 if subtotal >= FREE_OVER or subtotal == 0 else SHIPPING


# ---------- products ----------
def products(category=None, q=None, show_all=False):
    out = []
    for p in _read(P_FILE):
        if not show_all and not p["active"]:
            continue
        if category and p["category"] != category:
            continue
        if q and q.lower() not in (p["name"] + " " + p["latin"]).lower():
            continue
        out.append(p)
    return out


def get_product(pid):
    return next((p for p in _read(P_FILE) if p["id"] == pid), None)


def save_product(form, pid=None, image=None):
    """Validate admin form. Returns (product, errors)."""
    f, errors = {k: (v or "").strip() for k, v in form.items()}, []
    name = f.get("name", "")[:80]
    if not name: errors.append("Name is required.")
    if f.get("category") not in ("flowers", "seeds"): errors.append("Choose flowers or seeds.")
    try:
        price = round(float(f.get("price", "")), 2)
        if not 0 < price <= 10000: raise ValueError
    except ValueError:
        price = 0; errors.append("Price must be between 0.01 and 10000.")
    try:
        stock = int(f.get("stock", ""))
        if not 0 <= stock <= 100000: raise ValueError
    except ValueError:
        stock = 0; errors.append("Stock must be a whole number, 0 or more.")
    color = f.get("color", "#c2456b")
    if not re.fullmatch(r"#[0-9a-fA-F]{6}", color): errors.append("Colour must look like #c2456b."); color = "#c2456b"
    if errors:
        return None, errors
    with _lock:
        items = _read(P_FILE)
        cur = next((p for p in items if p["id"] == pid), None)
        if pid and not cur: return None, ["Product not found."]
        if not cur:
            base = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-") or "item"
            new_id, n = base, 2
            while any(p["id"] == new_id for p in items): new_id, n = f"{base}-{n}", n + 1
            cur = {"id": new_id}; items.append(cur)
        cur.update(name=name, latin=f.get("latin", "")[:80], category=f["category"], price=price,
                   stock=stock, color=color, description=f.get("description", "")[:1000],
                   care=f.get("care", "")[:600], featured="featured" in form, active="active" in form)
        if image: cur["image"] = image
        cur.setdefault("image", None)
        _write(P_FILE, items)
        return cur, []


def delete_product(pid):
    with _lock:
        _write(P_FILE, [p for p in _read(P_FILE) if p["id"] != pid])


# ---------- orders ----------
def create_order(customer, items):
    """Check the cart against REAL prices and stock, reduce stock, save. Returns (order, error)."""
    with _lock:
        prods = _read(P_FILE)
        by = {p["id"]: p for p in prods}
        want = {}
        for it in items if isinstance(items, list) else []:
            try:
                pid, qty = str(it["id"]), int(it["qty"])
            except (KeyError, TypeError, ValueError):
                return None, "Your cart could not be read."
            if not 1 <= qty <= 99: return None, "Quantities must be 1 to 99."
            want[pid] = want.get(pid, 0) + qty
        if not want: return None, "Your cart is empty."
        lines, sub = [], Decimal("0")
        for pid, qty in want.items():
            p = by.get(pid)
            if not p or not p["active"]: return None, "An item in your cart is no longer available."
            if p["stock"] < qty: return None, f"Only {p['stock']} of {p['name']} left."
            lines.append({"id": pid, "name": p["name"], "qty": qty, "price": p["price"]})
            sub += Decimal(str(p["price"])) * qty
        for l in lines: by[l["id"]]["stock"] -= l["qty"]
        ship = Decimal(str(shipping(float(sub))))
        orders = _read(O_FILE)
        n = max([int(o["id"][3:]) for o in orders] + [1000]) + 1
        order = {"id": f"FB-{n}", "created": datetime.now().strftime("%Y-%m-%d %H:%M"), "customer": customer,
                 "items": lines, "subtotal": float(sub), "shipping": float(ship), "total": float(sub + ship),
                 "status": "new"}
        orders.append(order)
        _write(P_FILE, prods); _write(O_FILE, orders)
        return order, None


def orders(status=None):
    return [o for o in reversed(_read(O_FILE)) if not status or o["status"] == status]


def set_status(oid, status):
    """Change status; cancelling returns stock to the shelf. Returns error text or None."""
    if status not in STATUSES: return "Unknown status."
    with _lock:
        allo, prods = _read(O_FILE), _read(P_FILE)
        o = next((x for x in allo if x["id"] == oid), None)
        if not o: return "Order not found."
        by = {p["id"]: p for p in prods}
        if status == "cancelled" and o["status"] != "cancelled":
            for l in o["items"]:
                if l["id"] in by: by[l["id"]]["stock"] += l["qty"]
        elif o["status"] == "cancelled" and status != "cancelled":
            if any(l["id"] not in by or by[l["id"]]["stock"] < l["qty"] for l in o["items"]):
                return "Not enough stock to reopen this order."
            for l in o["items"]: by[l["id"]]["stock"] -= l["qty"]
        o["status"] = status
        _write(O_FILE, allo); _write(P_FILE, prods)
    return None


def stats():
    ps, os_ = _read(P_FILE), _read(O_FILE)
    live = [o for o in os_ if o["status"] != "cancelled"]
    return {"products": len(ps), "low": [p for p in ps if p["stock"] <= 5],
            "new_orders": sum(o["status"] == "new" for o in os_), "orders": len(os_),
            "revenue": round(sum(o["total"] for o in live), 2)}
