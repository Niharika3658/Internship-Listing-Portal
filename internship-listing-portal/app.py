from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS
import sqlite3
import re
from pathlib import Path
from datetime import date

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "database" / "portal.db"
FRONTEND_DIR = BASE_DIR / "frontend"

app = Flask(__name__, static_folder=str(FRONTEND_DIR), static_url_path="")
CORS(app)

def get_db():
    DB_PATH.parent.mkdir(exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

def init_db():
    with get_db() as conn:
        conn.executescript("""
        CREATE TABLE IF NOT EXISTS internships (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            company TEXT NOT NULL,
            location TEXT NOT NULL,
            domain TEXT NOT NULL,
            duration TEXT NOT NULL,
            stipend TEXT NOT NULL,
            work_mode TEXT NOT NULL,
            description TEXT NOT NULL,
            requirements TEXT NOT NULL,
            benefits TEXT NOT NULL,
            deadline TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            internship_id INTEGER NOT NULL,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            phone TEXT NOT NULL,
            cover_note TEXT NOT NULL,
            resume_filename TEXT,
            applied_date TEXT NOT NULL,
            FOREIGN KEY (internship_id) REFERENCES internships(id),
            UNIQUE (internship_id, email)
        );
        """)
        count = conn.execute("SELECT COUNT(*) FROM internships").fetchone()[0]
        if count == 0:
            sample = [
                ("Web Development Intern", "BrightApps Technologies", "Chennai", "Web Development", "3 months", "Rs. 10,000 per month", "Hybrid",
                 "Work with a small product team to build and improve responsive web pages and features.",
                 "HTML, CSS, JavaScript basics; willingness to learn Git.", "Mentorship, project experience, certificate.", "2027-03-15"),
                ("Python Developer Intern", "CodeCraft Labs", "Hyderabad", "Software Development", "2 months", "Rs. 8,000 per month", "Remote",
                 "Assist in developing Python applications and writing clean, reusable code.",
                 "Python fundamentals, problem solving, basic SQL.", "Mentorship and hands-on tasks.", "2027-02-28"),
                ("UI/UX Design Intern", "PixelNest Studio", "Bengaluru", "Design", "3 months", "Rs. 7,500 per month", "Onsite",
                 "Create wireframes and user-friendly interfaces for web and mobile products.",
                 "Figma basics, visual design interest, communication.", "Portfolio project and design reviews.", "2027-03-10"),
                ("Data Analyst Intern", "InsightBridge", "Pune", "Data Analytics", "4 months", "Rs. 12,000 per month", "Hybrid",
                 "Clean datasets, prepare reports and help the team find useful trends.",
                 "Excel, basic SQL, analytical thinking.", "Real datasets and mentor support.", "2027-03-20"),
                ("Java Backend Intern", "NexaSoft", "Chennai", "Backend Development", "3 months", "Rs. 9,000 per month", "Remote",
                 "Build and test backend services with guidance from senior developers.",
                 "Core Java, OOP concepts, basic databases.", "Code reviews and completion certificate.", "2027-03-05"),
                ("Digital Marketing Intern", "MarketMinds", "Mumbai", "Marketing", "2 months", "Rs. 6,000 per month", "Hybrid",
                 "Support social media campaigns, content planning and performance reports.",
                 "Writing skills, creativity, basic social media knowledge.", "Campaign experience and feedback.", "2027-02-25"),
                ("Mobile App Developer Intern", "AppOrbit", "Hyderabad", "Mobile Development", "3 months", "Rs. 11,000 per month", "Onsite",
                 "Help create and test mobile application screens and features.",
                 "JavaScript or Java basics; interest in mobile apps.", "Practical development experience.", "2027-03-18"),
                ("Cloud Support Intern", "SkyGrid Systems", "Delhi", "Cloud Computing", "3 months", "Rs. 10,000 per month", "Remote",
                 "Learn cloud fundamentals and assist with basic deployment and support tasks.",
                 "Networking basics, Linux basics, curiosity.", "Guided learning and cloud project exposure.", "2027-03-12"),
                ("QA Testing Intern", "TestWise", "Kochi", "Software Testing", "2 months", "Rs. 5,000 per month", "Onsite",
                 "Prepare test cases, report bugs and verify fixes in web applications.",
                 "Attention to detail, basic web knowledge.", "Testing practice and mentor support.", "2027-02-27"),
                ("Database Intern", "DataRoot", "Visakhapatnam", "Database", "3 months", "Rs. 8,500 per month", "Hybrid",
                 "Assist with SQL queries, database design and data validation.",
                 "SQL basics, relational database concepts.", "Database project experience.", "2027-03-22")
            ]
            conn.executemany("""INSERT INTO internships
                (title, company, location, domain, duration, stipend, work_mode,
                 description, requirements, benefits, deadline)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""", sample)

def valid_email(email):
    return bool(re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email or ""))

@app.get("/")
def home():
    return send_from_directory(FRONTEND_DIR, "index.html")

@app.get("/api/internships")
def list_internships():
    search = request.args.get("search", "").strip()
    location = request.args.get("location", "").strip()
    domain = request.args.get("domain", "").strip()
    duration = request.args.get("duration", "").strip()
    stipend = request.args.get("stipend", "").strip()
    work_mode = request.args.get("work_mode", "").strip()
    sql = "SELECT * FROM internships WHERE 1=1"
    params = []
    if search:
        sql += " AND (title LIKE ? OR company LIKE ? OR domain LIKE ?)"
        params += [f"%{search}%"] * 3
    for field, value in [("location", location), ("domain", domain),
                         ("duration", duration), ("work_mode", work_mode)]:
        if value:
            sql += f" AND {field} = ?"
            params.append(value)
    if stipend:
        sql += " AND stipend LIKE ?"
        params.append(f"%{stipend}%")
    sql += " ORDER BY deadline ASC"
    with get_db() as conn:
        rows = conn.execute(sql, params).fetchall()
    return jsonify([dict(row) for row in rows])

@app.get("/api/internships/<int:internship_id>")
def internship_detail(internship_id):
    with get_db() as conn:
        row = conn.execute("SELECT * FROM internships WHERE id=?", (internship_id,)).fetchone()
    if row is None:
        return jsonify({"error": "Internship not found"}), 404
    return jsonify(dict(row))

@app.post("/api/applications")
def create_application():
    data = request.get_json(silent=True) or {}
    required = ["internship_id", "name", "email", "phone", "cover_note"]
    missing = [field for field in required if not str(data.get(field, "")).strip()]
    if missing:
        return jsonify({"error": "Please fill all required fields: " + ", ".join(missing)}), 400
    if not valid_email(data["email"].strip()):
        return jsonify({"error": "Please enter a valid email address."}), 400
    if not re.fullmatch(r"[0-9+\-\s]{10,15}", data["phone"].strip()):
        return jsonify({"error": "Please enter a valid phone number (10 to 15 digits or +, spaces, hyphens)."}), 400
    try:
        internship_id = int(data["internship_id"])
    except (TypeError, ValueError):
        return jsonify({"error": "Invalid internship ID."}), 400

    with get_db() as conn:
        internship = conn.execute("SELECT id FROM internships WHERE id=?", (internship_id,)).fetchone()
        if internship is None:
            return jsonify({"error": "Internship not found."}), 404
        try:
            cursor = conn.execute("""INSERT INTO applications
                (internship_id, name, email, phone, cover_note, resume_filename, applied_date)
                VALUES (?, ?, ?, ?, ?, ?, ?)""",
                (internship_id, data["name"].strip(), data["email"].strip().lower(),
                 data["phone"].strip(), data["cover_note"].strip(),
                 data.get("resume_filename", ""), date.today().isoformat()))
            application_id = cursor.lastrowid
        except sqlite3.IntegrityError:
            return jsonify({"error": "You have already applied to this internship using this email."}), 409
    return jsonify({"message": "Application submitted successfully!", "application_id": application_id}), 201

@app.get("/api/applications")
def list_applications():
    with get_db() as conn:
        rows = conn.execute("""SELECT a.*, i.title, i.company FROM applications a
                               JOIN internships i ON i.id=a.internship_id
                               ORDER BY a.id DESC""").fetchall()
    return jsonify([dict(row) for row in rows])

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
