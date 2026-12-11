from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__)

# Database connection
def connect_db():
    return sqlite3.connect("students.db")


# Create database table
def create_table():
    con = connect_db()

    con.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            course TEXT NOT NULL,
            phone TEXT NOT NULL
        )
    """)

    con.commit()
    con.close()


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# View students
@app.route("/students", methods=["GET"])
def get_students():
    con = connect_db()
    con.row_factory = sqlite3.Row

    students = con.execute(
        "SELECT * FROM students"
    ).fetchall()

    con.close()

    return jsonify([dict(s) for s in students])


# Add student
@app.route("/students", methods=["POST"])
def add_student():
    data = request.get_json()

    con = connect_db()

    con.execute(
        """INSERT INTO students
        (name, email, course, phone)
        VALUES (?, ?, ?, ?)""",
        (
            data["name"],
            data["email"],
            data["course"],
            data["phone"]
        )
    )

    con.commit()
    con.close()

    return jsonify({"message": "Student added successfully"}), 201


if __name__ == "__main__":
    create_table()
    app.run(debug=True)
    