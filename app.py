from flask import Flask, render_template, request, redirect, url_for, flash
from pathlib import Path
import sqlite3

app = Flask(__name__)
app.secret_key = "replace-with-a-secure-secret-key"
DB_PATH = Path(__file__).with_name("messages.db")

def init_db():
    with sqlite3.connect(DB_PATH) as con:
        con.execute("""
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                message TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

@app.route("/")
def home():
    return render_template("index.html")

@app.post("/contact")
def contact():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    message = request.form.get("message", "").strip()

    if not all([name, email, message]):
        flash("Please complete every field.")
        return redirect(url_for("home") + "#contact")

    with sqlite3.connect(DB_PATH) as con:
        con.execute(
            "INSERT INTO messages (name, email, message) VALUES (?, ?, ?)",
            (name, email, message)
        )
    flash("Thanks! Your message has been saved.")
    return redirect(url_for("home") + "#contact")

if __name__ == "__main__":
    init_db()
    app.run(debug=False)
