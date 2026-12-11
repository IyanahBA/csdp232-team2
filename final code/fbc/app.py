"""
Flower Business Co. - Flask app (Team 2)
Customer shop:  /          Admin panel:  /admin   (login required)

Run:    python app.py        then open http://127.0.0.1:5000
Check:  python check_team.py
Admin login (dev default): admin / admin123  -> set ADMIN_USERNAME / ADMIN_PASSWORD / SECRET_KEY before deploying.
"""
import os, secrets
from flask import Flask, render_template, request, abort, jsonify, redirect, url_for
from jinja2 import TemplateNotFound
import admin, models, store

# static_url_path="" lets your pages keep links such as "css/style.css"
app = Flask(__name__, static_folder="static", static_url_path="")
app.secret_key = os.environ.get("SECRET_KEY") or secrets.token_hex(32)
app.config.update(SESSION_COOKIE_SAMESITE="Lax", SESSION_COOKIE_SECURE=bool(os.environ.get("HTTPS")))
app.config["MAX_CONTENT_LENGTH"] = 3 * 1024 * 1024
app.register_blueprint(admin.bp)

PUBLIC_PAGES = {"about", "order", "catalog", "detail", "index"}


# ---------------- Customer interface ----------------
@app.route("/")
def home():
    return render_template("index.html", featured=[p for p in store.products() if p.get("featured")][:4])


@app.route("/catalog.html")
def catalog():
    cat, q = request.args.get("category"), request.args.get("q", "").strip()
    items = store.products(cat if cat in ("flowers", "seeds") else None, q)
    return render_template("catalog.html", items=items, cat=cat, q=q)


@app.route("/detail.html")
def detail():
    p = store.get_product(request.args.get("id", ""))
    if not p or not p["active"]: abort(404)
    return render_template("detail.html", p=p)


@app.route("/about.html")
def about():
    return render_template("about.html")


@app.route("/order.html")
def order():
    return render_template("order.html", form={}, error=None, free_over=store.FREE_OVER, ship=store.SHIPPING)


# AI-assisted: Claude
@app.route("/api/products")
def api_products():
    """Public price/stock list used by the cart page. Prices are re-checked on the server at checkout."""
    keys = ("id", "name", "price", "stock", "color", "image")
    return jsonify(products=[{k: p[k] for k in keys} for p in store.products()],
                   shipping=store.SHIPPING, free_over=store.FREE_OVER)


# AI-assisted: Claude
@app.route("/checkout", methods=["POST"])
def checkout():
    import json
    f = {k: request.form.get(k, "").strip()[:200] for k in ("name", "email", "phone", "address", "city", "zip")}
    try: cart = json.loads(request.form.get("cart", "[]"))
    except ValueError: cart = []
    error = None
    if not (f["name"] and f["address"] and f["city"] and "@" in f["email"]):
        error = "Please fill in name, a valid email and your delivery address."
    else:
        o, error = store.create_order(f, cart)
        if o: return render_template("order_done.html", o=o)
    return render_template("order.html", form=f, error=error, free_over=store.FREE_OVER, ship=store.SHIPPING), 400


@app.route("/<page>.html")
def page(page):
    if page not in PUBLIC_PAGES: abort(404)
    try:
        return render_template(page + ".html")
    except TemplateNotFound:
        abort(404)


@app.errorhandler(404)
def not_found(_):
    return render_template("404.html"), 404


# ---------------- Contact form (TODO 1 + 2 from the activity) ----------------
# Your form sends its data here:  <form action="/submit" method="post">
# AI-assisted: Claude
@app.route("/submit", methods=["POST"])
def submit():
    entry = {k: request.form.get(k, "").strip()[:2000] for k in ("name", "email", "message")}
    if not entry["name"] or not entry["message"]:
        return render_template("about.html", error="Please add your name and a message."), 400
    models.save_entry(entry)
    return render_template("thanks.html", entry=entry)


# Class activity needs this open. In production set PROTECT_ENTRIES=1 so only the admin can read messages.
@app.route("/entries")
def entries():
    if os.environ.get("PROTECT_ENTRIES") and not admin.is_admin():
        return redirect(url_for("admin.login"))
    return render_template("entries.html", entries=models.get_entries())


if __name__ == "__main__":
    app.run(debug=True)
