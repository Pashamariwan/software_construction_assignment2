from flask import Flask, request, jsonify, render_template, redirect

app = Flask(__name__)

students = []

# -------------------
# REST API 1
# -------------------

@app.route('/students', methods=['POST'])
def add_student_api():

    data = request.json

    student = {
        "id": len(students) + 1,
        "name": data["name"],
        "age": data["age"],
        "major": data["major"]
    }

    students.append(student)

    return jsonify({
        "message": "Student added"
    })

# -------------------
# REST API 2
# -------------------

@app.route('/students', methods=['GET'])
def get_students_api():
    return jsonify(students)

# -------------------
# Functionality 1
# Add Student UI
# -------------------

@app.route('/add', methods=['GET', 'POST'])
def add_student():

    if request.method == 'POST':

        student = {
            "id": len(students) + 1,
            "name": request.form['name'],
            "age": request.form['age'],
            "major": request.form['major']
        }

        students.append(student)

        return redirect('/')

    return render_template('add.html')

# -------------------
# Functionality 2
# View Students UI
# -------------------

@app.route('/')
def home():
    return render_template(
        'home.html',
        students=students
    )

# -------------------
# Functionality 3
# Search Student
# -------------------

@app.route('/search')
def search():

    keyword = request.args.get('name')

    result = []

    for student in students:
        if keyword.lower() in student['name'].lower():
            result.append(student)

    return render_template(
        'search.html',
        students=result
    )

# -------------------
# Functionality 4
# Delete Student
# -------------------

@app.route('/delete/<int:id>')
def delete_student(id):

    global students

    students = [
        s for s in students
        if s['id'] != id
    ]

    return redirect('/')

# -------------------
# Functionality 5
# Edit Student
# -------------------

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_student(id):

    student = next(
        s for s in students
        if s['id'] == id
    )

    if request.method == 'POST':

        student['name'] = request.form['name']
        student['age'] = request.form['age']
        student['major'] = request.form['major']

        return redirect('/')

    return render_template(
        'edit.html',
        student=student
    )

app.run(debug=True)