"""Admin interface: everything under /admin. Customers never see these pages."""
import hmac, os, secrets, time
from flask import current_app
from functools import wraps
from flask import Blueprint, render_template, request, redirect, url_for, session, abort, flash
import models, store

bp = Blueprint("admin", __name__, url_prefix="/admin")
ADMIN_USER = os.environ.get("ADMIN_USERNAME", "admin")
ADMIN_PASS = os.environ.get("ADMIN_PASSWORD", "admin123")   # CHANGE via environment variable
_fails = {}                                                  # ip -> (count, first_time)


def is_admin():
    return session.get("admin") is True


def login_required(view):
    @wraps(view)
    def wrapper(*a, **kw):
        return view(*a, **kw) if is_admin() else redirect(url_for("admin.login"))
    return wrapper


def csrf():
    session.setdefault("csrf", secrets.token_hex(16))
    return session["csrf"]


@bp.before_request
def check_csrf():
    if request.method == "POST" and not hmac.compare_digest(request.form.get("csrf", ""), session.get("csrf", "x")):
        abort(400)


@bp.context_processor
def inject():
    return {"csrf": csrf(), "default_pw": ADMIN_PASS == "admin123"}


# AI-assisted: Claude
@bp.route("/login", methods=["GET", "POST"])
def login():
    ip = request.remote_addr
    count, first = _fails.get(ip, (0, time.time()))
    if time.time() - first > 300: count, first = 0, time.time()
    if request.method == "POST":
        if count >= 5:
            flash("Too many attempts. Try again in a few minutes.")
        elif hmac.compare_digest(request.form.get("username", ""), ADMIN_USER) and \
                hmac.compare_digest(request.form.get("password", ""), ADMIN_PASS):
            session.clear(); session["admin"] = True; _fails.pop(ip, None)
            return redirect(url_for("admin.dashboard"))
        else:
            _fails[ip] = (count + 1, first); flash("Wrong username or password.")
    return render_template("admin/login.html")


@bp.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return redirect(url_for("admin.login"))


# AI-assisted: Claude
@bp.route("/")
@login_required
def dashboard():
    return render_template("admin/dashboard.html", s=store.stats(), recent=store.orders()[:5],
                           messages=len(models.get_entries()))


# AI-assisted: Claude
@bp.route("/products")
@login_required
def products():
    return render_template("admin/products.html", items=store.products(q=request.args.get("q"), show_all=True))


# AI-assisted: Claude
@bp.route("/products/new", methods=["GET", "POST"])
@bp.route("/products/<pid>", methods=["GET", "POST"])
@login_required
def product_form(pid=None):
    p = store.get_product(pid) if pid else {"color": "#c2456b", "category": "flowers", "active": True}
    if pid and not p: abort(404)
    errors = []
    if request.method == "POST":
        image, errors = save_upload(request.files.get("image"))
        saved = None
        if not errors:
            saved, errors = store.save_product(request.form, pid, image)
        if saved:
            flash(f"Saved {saved['name']}.")
            return redirect(url_for("admin.products"))
        p = {**p, **request.form.to_dict(), "active": "active" in request.form, "featured": "featured" in request.form}
    return render_template("admin/product_form.html", p=p, errors=errors, editing=bool(pid))


def save_upload(f):
    """Accept a real photo (png/jpg/webp, max 2 MB). Returns (url or None, errors)."""
    if not f or not f.filename: return None, []
    data = f.read(2 * 1024 * 1024 + 1)
    kinds = {b"\x89PNG": "png", b"\xff\xd8\xff": "jpg", b"RIFF": "webp"}
    ext = next((e for m, e in kinds.items() if data.startswith(m)), None)
    if len(data) > 2 * 1024 * 1024 or not ext or (ext == "webp" and data[8:12] != b"WEBP"):
        return None, ["Photo must be a PNG, JPG or WEBP under 2 MB."]
    folder = os.path.join(current_app.static_folder, "uploads"); os.makedirs(folder, exist_ok=True)
    name = f"{secrets.token_hex(8)}.{ext}"
    with open(os.path.join(folder, name), "wb") as out: out.write(data)
    return f"/uploads/{name}", []


@bp.route("/products/<pid>/delete", methods=["POST"])
@login_required
def product_delete(pid):
    store.delete_product(pid); flash("Product deleted.")
    return redirect(url_for("admin.products"))


# AI-assisted: Claude
@bp.route("/orders")
@login_required
def orders():
    return render_template("admin/orders.html", items=store.orders(request.args.get("status")), statuses=store.STATUSES)


@bp.route("/orders/<oid>/status", methods=["POST"])
@login_required
def order_status(oid):
    err = store.set_status(oid, request.form.get("status", ""))
    flash(err or f"Order {oid} updated.")
    return redirect(url_for("admin.orders"))


@bp.route("/messages")
@login_required
def messages():
    return render_template("entries.html", entries=list(reversed(models.get_entries())), admin=True)
