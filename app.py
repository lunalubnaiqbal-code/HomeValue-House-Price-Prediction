
from flask import Flask, render_template, request, redirect, url_for
import joblib
import pandas as pd
import sqlite3

app = Flask(__name__)
app.secret_key = "homevalue-secret-key"

model = joblib.load("house_price_model.pkl")


def get_db_connection():
    conn = sqlite3.connect("homevalue.db")
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_db_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS predictions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                location TEXT,
                area REAL,
                bhk INTEGER,
                bathrooms INTEGER,
                age INTEGER,
                furnishing TEXT,
                predicted_price REAL
            )
        """)
        conn.commit()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/dashboard")
def dashboard():
    with get_db_connection() as conn:
        predictions = conn.execute(
            "SELECT * FROM predictions ORDER BY id DESC"
        ).fetchall()

        total = conn.execute(
            "SELECT COUNT(*) FROM predictions"
        ).fetchone()[0]

        average = conn.execute(
            "SELECT AVG(predicted_price) FROM predictions"
        ).fetchone()[0]

    return render_template(
        "dashboard.html",
        predictions=predictions,
        total=total,
        average=average or 0
    )


@app.route("/predict", methods=["GET", "POST"])
def predict():
    if request.method == "POST":
        try:
            location = request.form["location"]
            area = float(request.form["area"])
            bhk = int(request.form["bhk"])
            bathrooms = int(request.form["bathrooms"])
            age = int(request.form["age"])
            furnishing = request.form["furnishing"]

            if area <= 0 or not 1 <= bhk <= 5 or not 1 <= bathrooms <= 4 or not 0 <= age <= 30:
                return "Please enter valid property details."

            data = pd.DataFrame([{
                "location": location,
                "area": area,
                "bhk": bhk,
                "bathrooms": bathrooms,
                "age": age,
                "furnishing": furnishing
            }])

            predicted_price = float(model.predict(data)[0])

            with get_db_connection() as conn:
                conn.execute("""
                    INSERT INTO predictions
                    (location, area, bhk, bathrooms, age,
                     furnishing, predicted_price)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                """, (
                    location, area, bhk, bathrooms,
                    age, furnishing, predicted_price
                ))
                conn.commit()

            return render_template(
                "result.html",
                location=location,
                area=area,
                bhk=bhk,
                bathrooms=bathrooms,
                age=age,
                furnishing=furnishing,
                predicted_price=predicted_price
            )

        except Exception as e:
            return f"Prediction error: {e}"

    return render_template("predict.html")


@app.route("/history")
def history():
    with get_db_connection() as conn:
        predictions = conn.execute(
            "SELECT * FROM predictions ORDER BY id DESC"
        ).fetchall()

    return render_template(
        "history.html",
        predictions=predictions
    )


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/contact")
def contact():
    return render_template("contact.html")


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
