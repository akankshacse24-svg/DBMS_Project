from flask import Flask, render_template, request, redirect,session
import mysql.connector

app = Flask(__name__)
app.secret_key = "abc123"

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="191815",
    database="education_system"
)

cursor = db.cursor(buffered=True)

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/login', methods=['POST'])
def login():
    role = request.form['role']
    username = request.form['username']
    password = request.form['password']

    if role == "student":
        cursor.execute("SELECT * FROM students WHERE email=%s AND password=%s",(username,password))
        user = cursor.fetchone()

        if user:
            session['name'] = user[1]
            session['email'] = user[2]
            return redirect('/student')
        else:
            return "Invalid Student Login"

    elif role == "faculty":
        cursor.execute("SELECT * FROM faculty WHERE email=%s AND password=%s",(username,password))
        user = cursor.fetchone()

        if user:
            session['name'] = user[1]
            session['email'] = user[2]
            return redirect('/faculty')
        else:
            return "Invalid Faculty Login"

@app.route('/student')
def student():
    return render_template("student_dashboard.html")

@app.route('/faculty')
def faculty():
    return render_template("faculty_dashboard.html")

@app.route('/student_courses')
def student_courses():
    return render_template("student_courses.html")

@app.route('/student_assignments')
def student_assignments():
    return render_template("student_assignments.html")

@app.route('/student_grades')
def student_grades():
    return render_template("student_grades.html")

@app.route('/faculty_courses')
def faculty_courses():
    return render_template("faculty_courses.html")

@app.route('/faculty_assignments')
def faculty_assignments():
    cursor.execute("SELECT * FROM assignments")
    data = cursor.fetchall()
    return render_template("faculty_assignments.html", assignments=data)


@app.route('/add_assignment', methods=['POST'])
def add_assignment():
    course_id = request.form['course_id']
    title = request.form['title']
    description = request.form['description']
    due_date = request.form['due_date']

    cursor.execute(
        "INSERT INTO assignments(course_id,title,description,due_date) VALUES(%s,%s,%s,%s)",
        (course_id,title,description,due_date)
    )
    db.commit()
    return redirect('/faculty_assignments')


@app.route('/delete_assignment/<int:id>')
def delete_assignment(id):
    cursor.execute("DELETE FROM assignments WHERE assignment_id=%s",(id,))
    db.commit()
    return redirect('/faculty_assignments')


@app.route('/faculty_grades')
def faculty_grades():
    cursor.execute("SELECT * FROM grades")
    data = cursor.fetchall()
    return render_template("faculty_grades.html", grades=data)


@app.route('/add_grade', methods=['POST'])
def add_grade():
    student_id = request.form['student_id']
    assignment_id = request.form['assignment_id']
    marks = request.form['marks']

    cursor.execute(
        "INSERT INTO grades(student_id,assignment_id,marks) VALUES(%s,%s,%s)",
        (student_id,assignment_id,marks)
    )
    db.commit()
    return redirect('/faculty_grades')

@app.route('/profile')
def profile():
    return render_template(
        "profile.html",
        name=session.get('name'),
        email=session.get('email')
    )

@app.route('/logout')
def logout():
    return redirect('/')

app.run(debug=True)
