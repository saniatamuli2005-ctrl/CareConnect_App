


from flask import Flask, render_template, request, jsonify
import sqlite3
from pathlib import Path

app = Flask(__name__)

DATABASE = Path(__file__).parent / "careconnect.db"


# Connect to the database
def get_db_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


# Create database and add helpline records
def create_database():

    connection = get_db_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS helplines (
            helpline_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            phone_number TEXT NOT NULL,
            description TEXT,
            availability TEXT
        )
    """)

    helplines = [
        (
            "Emergency Response Support System",
            "Emergency",
            "112",
            "National emergency assistance for police, fire and medical emergencies.",
            "24/7"
        ),
        (
            "Women Helpline",
            "Women",
            "181",
            "Support and assistance for women in distress.",
            "24/7 (availability may vary by state)"
        ),
        (
            "Child Helpline",
            "Children",
            "1098",
            "Assistance for children in distress or in need of care and protection.",
            "24/7"
        ),
        (
            "Tele-MANAS",
            "Mental Health",
            "14416",
            "Government mental health support and counselling service.",
            "24/7"
        ),
        (
            "Elderline - National Helpline for Senior Citizens",
            "Senior Citizens",
            "14567",
            "Information, guidance, emotional support and assistance for senior citizens.",
            "8 AM to 8 PM"
        ),
        (
            "National Ambulance Service",
            "Healthcare",
            "102",
            "Ambulance assistance. Service availability may vary by location.",
            "Availability may vary by location"
        )
    ]

    # Insert only records that do not already exist
    for item in helplines:

        existing = connection.execute("""
            SELECT helpline_id
            FROM helplines
            WHERE name = ? AND category = ?
        """, (item[0], item[1])).fetchone()

        if existing is None:
            connection.execute("""
                INSERT INTO helplines
                (name, category, phone_number, description, availability)
                VALUES (?, ?, ?, ?, ?)
            """, item)

    connection.commit()
    connection.close()


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Search and retrieve helplines
@app.route("/api/helplines")
def get_helplines():

    search = request.args.get("search", "").strip()
    category = request.args.get("category", "").strip()

    connection = get_db_connection()

    query = """
        SELECT * FROM helplines
        WHERE 1=1
    """

    values = []

    if search:
        query += """
            AND (
                name LIKE ?
                OR category LIKE ?
                OR description LIKE ?
                OR phone_number LIKE ?
            )
        """

        keyword = f"%{search}%"
        values.extend([keyword, keyword, keyword, keyword])

    if category:
        query += " AND category = ?"
        values.append(category)

    query += " ORDER BY name"

    records = connection.execute(query, values).fetchall()

    connection.close()

    return jsonify([dict(record) for record in records])


# Run the application
if __name__ == "__main__":

    create_database()

    app.run(debug=True)
