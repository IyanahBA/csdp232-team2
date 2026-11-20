"""
Team Activity 5 - Make Your Website's Form Work
Flask runs YOUR team's website and saves what people send with your form.

Run:    python app.py        then open http://127.0.0.1:5000
Check:  python check_team.py

AI rule: you may use AI to help with TODO 1-2. Add the comment
# AI-assisted: <tool name>  above any route that AI helped write.
"""
from flask import Flask, render_template, request, abort
from jinja2 import TemplateNotFound
import models

# static_url_path="" lets your pages keep links such as "css/style.css"
app = Flask(__name__, static_folder="static", static_url_path="")


# ---------------- Supplied: show your own pages (no changes) ----------------
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/catalog.html")
def catalog():
    return render_template("catalog.html")

@app.route("/about.html")
def about():
    return render_template("about.html")

@app.route("/detail.html")
def detail():
    return render_template("detail.html")

@app.route("/order.html")
def order():
    return render_template("order.html")


@app.route("/<page>.html")
def page(page):
    try:
        return render_template(page + ".html")
    except TemplateNotFound:
        abort(404)


# ---------------- TODO 1: receive and save the form ----------------
# Your form sends its data here:  <form action="/submit" method="post">
@app.route("/submit", methods=["POST"])
def submit():
    # TODO 1: replace the line below with these three lines:
    #     entry = request.form.to_dict()
    #     models.save_entry(entry)
    #     return render_template("thanks.html", entry=entry)
        entry = request.form.to_dict()
        models.save_entry(entry)
        return render_template("thanks.html", entry=entry)


# ---------------- TODO 2: show everything that was sent ----------------
@app.route("/entries")
def entries():
    # TODO 2: replace the line below with:
    #     return render_template("entries.html", entries=models.get_entries())
        return render_template("entries.html", entries=models.get_entries())


if __name__ == "__main__":
    app.run(debug=True)
