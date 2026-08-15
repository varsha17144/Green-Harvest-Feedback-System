from flask import Flask, render_template, request, redirect, url_for, flash, session
import os
import sqlite3
from functools import wraps

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "feedback.db")

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", os.urandom(32))

ADMIN_USERNAME = os.environ.get("ADMIN_USERNAME", "admin")
ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "vs1723")


def init_db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS feedback (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            farmer_name TEXT,
            contact TEXT,
            product TEXT NOT NULL,
            rating INTEGER,
            message TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()


def admin_required(view):
    @wraps(view)
    def wrapped_view(*args, **kwargs):
        if not session.get("admin_logged_in"):
            flash("Please log in as an administrator.")
            return redirect(url_for("admin_login"))
        return view(*args, **kwargs)

    return wrapped_view


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/submit", methods=["POST"])
def submit():
    farmer_name = request.form.get("farmer_name", "").strip()
    contact = request.form.get("contact", "").strip()
    product = request.form.get("product", "").strip()
    rating = request.form.get("rating", "").strip()
    message = request.form.get("message", "").strip()

    if not product or not message:
        flash("Please provide the product name and feedback message.")
        return redirect(url_for("home"))

    try:
        rating_int = int(rating) if rating else None
        if rating_int is not None and not 1 <= rating_int <= 5:
            rating_int = None
    except ValueError:
        rating_int = None

    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        """INSERT INTO feedback
           (farmer_name, contact, product, rating, message)
           VALUES (?, ?, ?, ?, ?)""",
        (farmer_name, contact, product, rating_int, message),
    )
    conn.commit()
    conn.close()

    return render_template("feedback.html", product=product)


@app.route("/admin")
def admin_login():
    return render_template("admin.html")


@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username", "")
    password = request.form.get("password", "")

    if ADMIN_PASSWORD and username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
        session["admin_logged_in"] = True
        return redirect(url_for("view_feedback"))

    flash("Invalid credentials. Please check the administrator username and password.")
    return redirect(url_for("admin_login"))


@app.route("/view")
@admin_required
def view_feedback():
    conn = sqlite3.connect(DB_PATH)
    data = conn.execute(
        """SELECT id, farmer_name, contact, product, rating, message, created_at
           FROM feedback ORDER BY created_at DESC"""
    ).fetchall()
    conn.close()
    return render_template("view.html", data=data)


@app.route("/delete/<int:fid>", methods=["POST"])
@admin_required
def delete_feedback(fid):
    conn = sqlite3.connect(DB_PATH)
    conn.execute("DELETE FROM feedback WHERE id = ?", (fid,))
    conn.commit()
    conn.close()
    flash("Feedback deleted successfully.")
    return redirect(url_for("view_feedback"))


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("admin_login"))


if __name__ == "__main__":
    init_db()
    app.run(debug=os.environ.get("FLASK_DEBUG", "0") == "1")
