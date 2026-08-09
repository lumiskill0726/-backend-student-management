from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)


students = [
    {
        "id": 1,
        "name": "Pranati",
        "age": 15,
    },
    {
        "id": 2,
        "name": "Bhavesh",
        "age": 25,
    }
]


# HOME
@app.route('/')
def home():
    return "Welcome to the Home Page!"


# GET ALL STUDENTS
@app.route('/student')
def student():
    return jsonify(students)


# GET ONE STUDENT
@app.route('/student/<int:id>')
def get_one_student(id):

    for student in students:

        if student['id'] == id:
            return jsonify(student)

    return jsonify({
        "message": "Student not found"
    }), 404


# ADD STUDENT
@app.route("/student/add", methods=["POST"])
def add_student():

    data = request.json

    students.append(data)

    return jsonify({
        "message": "Student added successfully",
        "student": data
    }), 201


# DELETE STUDENT
@app.route("/student/delete/<int:id>", methods=["DELETE"])
def delete_student(id):

    for student in students:

        if student['id'] == id:

            students.remove(student)

            return jsonify({
                "message": "Student deleted successfully"
            }), 200

    return jsonify({
        "message": "Student not found"
    }), 404


# UPDATE STUDENT
@app.route("/student/update/<int:id>", methods=["PUT"])
def update_student(id):

    data = request.json

    for student in students:

        if student['id'] == id:

            student.update(data)

            return jsonify({
                "message": "Student updated successfully",
                "student": student
            }), 200

    return jsonify({
        "message": "Student not found"
    }), 404

if __name__ == "__main__":
    app.run(debug=True)