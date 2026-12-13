from flask import Flask, render_template, request, redirect, url_for, flash
from database import init_db, get_db_connection

app = Flask(__name__)
app.config["SECRET_KEY"] = "change-this-before-production"

@app.route("/")
def index():
    search = request.args.get("search", "").strip()
    conn = get_db_connection()
    if search:
        students = conn.execute(
            """SELECT * FROM students
               WHERE name LIKE ? OR email LIKE ? OR department LIKE ?
               ORDER BY id DESC""",
            (f"%{search}%", f"%{search}%", f"%{search}%")
        ).fetchall()
    else:
        students = conn.execute("SELECT * FROM students ORDER BY id DESC").fetchall()
    conn.close()
    return render_template("index.html", students=students, search=search)

@app.route("/students/add", methods=["GET", "POST"])
def add_student():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        department = request.form.get("department", "").strip()
        age_text = request.form.get("age", "").strip()

        if not all([name, email, department, age_text]):
            flash("Please fill in all fields.", "error")
            return render_template("add_student.html", student=request.form)

        try:
            age = int(age_text)
            if age < 1 or age > 120:
                raise ValueError
        except ValueError:
            flash("Age must be a number between 1 and 120.", "error")
            return render_template("add_student.html", student=request.form)

        conn = get_db_connection()
        try:
            conn.execute(
                "INSERT INTO students (name, email, department, age) VALUES (?, ?, ?, ?)",
                (name, email, department, age)
            )
            conn.commit()
        except Exception:
            conn.close()
            flash("Could not add student. The email may already be registered.", "error")
            return render_template("add_student.html", student=request.form)
        conn.close()
        flash("Student added successfully.", "success")
        return redirect(url_for("index"))

    return render_template("add_student.html", student={})

@app.route("/students/<int:student_id>/edit", methods=["GET", "POST"])
def edit_student(student_id):
    conn = get_db_connection()
    student = conn.execute("SELECT * FROM students WHERE id = ?", (student_id,)).fetchone()
    if student is None:
        conn.close()
        return "Student not found", 404

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        department = request.form.get("department", "").strip()
        age_text = request.form.get("age", "").strip()

        if not all([name, email, department, age_text]):
            flash("Please fill in all fields.", "error")
            conn.close()
            return render_template("add_student.html", student=request.form, editing=True)

        try:
            age = int(age_text)
            if age < 1 or age > 120:
                raise ValueError
        except ValueError:
            flash("Age must be a number between 1 and 120.", "error")
            conn.close()
            return render_template("add_student.html", student=request.form, editing=True)

        try:
            conn.execute(
                """UPDATE students SET name = ?, email = ?, department = ?, age = ?
                   WHERE id = ?""",
                (name, email, department, age, student_id)
            )
            conn.commit()
        except Exception:
            conn.close()
            flash("Could not update student. The email may already be registered.", "error")
            return render_template("add_student.html", student=request.form, editing=True)
        conn.close()
        flash("Student updated successfully.", "success")
        return redirect(url_for("index"))

    conn.close()
    return render_template("add_student.html", student=student, editing=True)

@app.route("/students/<int:student_id>/delete", methods=["POST"])
def delete_student(student_id):
    conn = get_db_connection()
    conn.execute("DELETE FROM students WHERE id = ?", (student_id,))
    conn.commit()
    conn.close()
    flash("Student deleted successfully.", "success")
    return redirect(url_for("index"))

@app.route("/health")
def health():
    return {"status": "ok"}, 200

if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000, debug=True)
