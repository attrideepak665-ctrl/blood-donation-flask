import sqlite3
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

DB = "donors.db"
GROUPS = ["A+", "A-", "B+", "B-", "O+", "O-", "AB+", "AB-"]


def init_db():
    conn = sqlite3.connect(DB)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS donors (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER NOT NULL,
            blood_group TEXT NOT NULL,
            city TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()


def donor_exists(name, city):
    conn = sqlite3.connect(DB)
    row = conn.execute(
        "SELECT 1 FROM donors WHERE LOWER(name) = LOWER(?) AND LOWER(city) = LOWER(?)",
        (name, city),
    ).fetchone()
    conn.close()
    return row is not None


@app.route("/")
def home():
    return redirect(url_for("register"))


@app.route("/register", methods=["GET", "POST"])
def register():
    error = None
    if request.method == "POST":
        name = request.form["name"].strip()
        age_text = request.form["age"].strip()
        blood_group = request.form["blood_group"]
        city = request.form["city"].strip()

        if name == "":
            error = "Name is required."
        elif not age_text.isdigit():
            error = "Age must be a number."
        elif int(age_text) < 18 or int(age_text) > 65:
            error = "Age must be between 18 and 65."
        elif blood_group not in GROUPS:
            error = "Please choose a valid blood group."
        elif city == "":
            error = "City is required."
        elif donor_exists(name, city):
            error = "This donor is already registered."
        else:
            conn = sqlite3.connect(DB)
            conn.execute(
                "INSERT INTO donors (name, age, blood_group, city) VALUES (?, ?, ?, ?)",
                (name, int(age_text), blood_group, city),
            )
            conn.commit()
            conn.close()
            return redirect(url_for("thanks", name=name))
    return render_template("register.html", error=error, groups=GROUPS)


@app.route("/thanks/<name>")
def thanks(name):
    return render_template("thanks.html", name=name)


@app.route("/donors")
def list_donors():
    selected = request.args.get("blood_group", "")
    city = request.args.get("city", "").strip()

    query = "SELECT name, age, blood_group, city FROM donors"
    conditions = []
    values = []

    if selected != "":
        conditions.append("blood_group = ?")
        values.append(selected)
    if city != "":
        conditions.append("LOWER(city) LIKE LOWER(?)")
        values.append(f"%{city}%")

    if conditions:
        query += " WHERE " + " AND ".join(conditions)
    query += " ORDER BY name COLLATE NOCASE"

    conn = sqlite3.connect(DB)
    rows = conn.execute(query, values).fetchall()
    conn.close()
    return render_template(
        "donors.html", donors=rows, groups=GROUPS, selected=selected, city=city
    )


init_db()

if __name__ == "__main__":
    app.run(debug=True)