from flask import Flask, render_template, request, redirect, url_for, session, jsonify
import random
from datetime import datetime
import csv
import os

app = Flask(__name__)
app.secret_key = "change_this_to_a_secure_random_key"  # <- change for production

CLICK_CSV = "clicks.csv"

# ensure CSV exists with header
if not os.path.exists(CLICK_CSV):
    with open(CLICK_CSV, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["username", "version", "element", "ip", "timestamp"])

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip() or "anon"
        session["username"] = username

        # assign version if not already assigned
        if "version" not in session:
            # simple 50/50 distribution. To change split: use weights
            session["version"] = random.choice(["A", "B"])
        return redirect(url_for("home"))
    else:
        return render_template("login.html")

@app.route("/home")
def home():
    if "username" not in session:
        return redirect(url_for("login"))

    version = session.get("version", None)
    if version == "A":
        return render_template("homeA.html", username=session["username"], version="A")
    else:
        # default to B if something weird
        return render_template("homeB.html", username=session["username"], version="B")

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("index"))

@app.route("/track", methods=["POST"])
def track():
    data = request.get_json() or {}
    username = data.get("username", session.get("username", "anon"))
    version = data.get("version", session.get("version", "unknown"))
    element = data.get("element", "")
    ip = request.remote_addr or "unknown"
    timestamp = datetime.utcnow().isoformat() + "Z"

    # append to CSV
    with open(CLICK_CSV, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([username, version, element, ip, timestamp])

    return jsonify({"status": "ok"}), 204

if __name__ == "__main__":
    # Use debug only for local development
    app.run(host="0.0.0.0", port=5000, debug=True)
