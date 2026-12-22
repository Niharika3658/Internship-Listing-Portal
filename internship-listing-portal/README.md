# Internship Listing Portal

A beginner-friendly full-stack internship listing and application portal built with HTML, CSS, JavaScript, Flask and SQLite.

## Features
- Internship cards with keyword search.
- Filters for location, domain, duration and work mode.
- Internship detail page.
- Application form with frontend and backend validation.
- SQLite storage for internships and applications.
- Duplicate application prevention for the same internship and email.
- Confirmation page with application ID.
- Responsive desktop and mobile layout.

## Requirements
- Python 3.10 or later
- Internet connection only if you want the optional Google Fonts to load. The app itself works without it.

## Run on Windows (PowerShell)

1. Extract the ZIP file.
2. Open the extracted `internship-listing-portal` folder in VS Code.
3. Open Terminal in VS Code.
4. Create a virtual environment:

   ```powershell
   python -m venv venv
   ```

5. Activate it:

   ```powershell
   .\venv\Scripts\Activate.ps1
   ```

   If PowerShell blocks activation, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` in that terminal, then activate again.

6. Install packages:

   ```powershell
   pip install -r requirements.txt
   ```

7. Start the app:

   ```powershell
   python app.py
   ```

8. Open `http://127.0.0.1:5000` in Chrome.

The SQLite database is created automatically at `database/portal.db` the first time the app starts.

## Project structure

```text
internship-listing-portal/
├── frontend/
│   ├── index.html
│   ├── detail.html
│   ├── apply.html
│   ├── success.html
│   ├── style.css
│   ├── script.js
│   ├── detail.js
│   └── apply.js
├── database/
│   └── portal.db (created automatically)
├── data/
│   └── sample_internships.json
├── tests/
│   └── test_cases.md
├── app.py
├── requirements.txt
└── README.md
```

## API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/internships` | List internships; supports search and filters |
| GET | `/api/internships/<id>` | Get internship details |
| POST | `/api/applications` | Submit an application |
| GET | `/api/applications` | View applications (demo/admin endpoint) |

Example search:
`GET /api/internships?search=design&location=Chennai&work_mode=Hybrid`

Example application JSON:
```json
{
  "internship_id": 1,
  "name": "Priya Sharma",
  "email": "priya@example.com",
  "phone": "9876543210",
  "cover_note": "I am interested in front-end development."
}
```

## Test with Postman
- Start the Flask server.
- Send `GET http://127.0.0.1:5000/api/internships`.
- Send `GET http://127.0.0.1:5000/api/internships/1`.
- Send `POST http://127.0.0.1:5000/api/applications`.
- Set Body → raw → JSON and use the example JSON above.
- Repeat the POST with the same internship ID and email; expect HTTP 409.
- Send `GET http://127.0.0.1:5000/api/applications` to inspect saved applications.

## Notes / scope
- The resume field in this starter project accepts a filename as text. It does not upload a real file. Real PDF/DOCX upload requires an upload endpoint, size/type checks and storage configuration.
- Email notifications, admin login, application status management, pagination and sorting are optional extensions and are not included.
- Sample company and student data are fictional.
- This is a learning/demo project, not a production recruitment system.
