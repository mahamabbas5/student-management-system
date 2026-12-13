# Student Management System

A beginner-friendly, database-backed Student Management System built with Python, Flask, and SQLite for DevOps Assignment 3.

## Features
- Add, list, edit, and delete student records
- Search by student name, email, or department
- Input validation and duplicate-email protection
- SQLite database persistence
- Health-check endpoint at `/health`

## Requirements
- Python 3.10 or newer
- pip

## Run locally (Windows PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python database.py
python app.py
```

Open http://127.0.0.1:5000

If PowerShell blocks activation, run this once in the current terminal:
`Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`

## Database
SQLite creates `students.db` automatically when `database.py` is run. The database file is intentionally excluded from Git.

## Routes
- `GET /` - list and search students
- `GET, POST /students/add` - add a student
- `GET, POST /students/<id>/edit` - edit a student
- `POST /students/<id>/delete` - delete a student
- `GET /health` - health check
