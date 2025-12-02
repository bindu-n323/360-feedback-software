from flask import Flask, jsonify, render_template, request, redirect, url_for, session, flash
import sqlite3
from functools import wraps

app = Flask(__name__)

# ------------------- CONFIG -------------------
app.secret_key = "bindu123"        # change to anything random
ADMIN_USERNAME = "admin"                # <-- change this to your username
ADMIN_PASSWORD = "admin123"              # <-- change this to your password

DB_PATH = "data/news.db"


# ------------------- PROTECT ROUTES -------------------
def require_login(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        if not session.get("logged_in"):
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    return wrapper


# ------------------- LOGIN PAGE -------------------
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")

        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
            session["logged_in"] = True
            flash("✅ Login successful!", "success")
            return redirect(url_for("index"))
        else:
            flash("❌ Incorrect username or password.", "error")
            return redirect(url_for("login"))

    return render_template("login.html")


# ------------------- LOGOUT -------------------
@app.route("/logout")
def logout():
    session.clear()
    flash("You’ve been logged out.", "info")
    return redirect(url_for("login"))


# ------------------- DASHBOARD -------------------
@app.route("/")
@require_login
def index():
    return render_template("index.html")   # your existing dashboard remains unchanged


# ------------------- NEWS API -------------------
@app.route("/api/news")
@require_login
def api_news():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()

    cur.execute("""
        SELECT title, sentiment, fetched_at, link,
               CASE
                   WHEN language IS NULL OR language = '' THEN 'hi'
                   ELSE language
               END AS language
        FROM news
        ORDER BY datetime(fetched_at) DESC
    """)

    rows = [dict(row) for row in cur.fetchall()]
    conn.close()
    return jsonify(rows)


# ------------------- RUN SERVER -------------------
if __name__ == "__main__":
    app.run(debug=True, port=8000)
