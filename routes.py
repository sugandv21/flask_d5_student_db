from flask import Blueprint, render_template, request, redirect, url_for, jsonify
from models import Student
from extensions import db

main = Blueprint("main", __name__)

# HTML Routes
@main.route("/")
def index():
    students = Student.query.all()
    return render_template("index.html", students=students)

@main.route("/add", methods=["GET", "POST"])
def add_student():
    if request.method == "POST":
        name = request.form["name"]
        roll_no = request.form["roll_no"]
        email = request.form["email"]
        age = int(request.form["age"])

        student = Student(name=name, roll_no=roll_no, email=email, age=age)
        db.session.add(student)
        db.session.commit()
        return redirect(url_for("main.index"))
    return render_template("add_student.html")

@main.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_student(id):
    student = Student.query.get_or_404(id)
    if request.method == "POST":
        student.name = request.form["name"]
        student.roll_no = request.form["roll_no"]
        student.email = request.form["email"]
        student.age = int(request.form["age"])
        db.session.commit()
        return redirect(url_for("main.index"))
    return render_template("edit_student.html", student=student)

@main.route("/delete/<int:id>")
def delete_student(id):
    student = Student.query.get_or_404(id)
    db.session.delete(student)
    db.session.commit()
    return redirect(url_for("main.index"))

# API Routes (JSON for Postman)
@main.route("/api/students", methods=["GET"])
def api_get_students():
    students = Student.query.all()
    return jsonify([{
        "id": s.id,
        "name": s.name,
        "roll_no": s.roll_no,
        "email": s.email,
        "age": s.age
    } for s in students])

@main.route("/api/students", methods=["POST"])
def api_add_student():
    data = request.get_json()
    student = Student(
        name=data.get("name"),
        roll_no=data.get("roll_no"),
        email=data.get("email"),
        age=int(data.get("age", 0))
    )
    db.session.add(student)
    db.session.commit()
    return jsonify({
        "id": student.id,
        "name": student.name,
        "roll_no": student.roll_no,
        "email": student.email,
        "age": student.age
    }), 201

@main.route("/api/students/<int:id>", methods=["PUT"])
def api_edit_student(id):
    student = Student.query.get_or_404(id)
    data = request.get_json()
    student.name = data.get("name", student.name)
    student.roll_no = data.get("roll_no", student.roll_no)
    student.email = data.get("email", student.email)
    student.age = int(data.get("age", student.age))
    db.session.commit()
    return jsonify({
        "id": student.id,
        "name": student.name,
        "roll_no": student.roll_no,
        "email": student.email,
        "age": student.age
    })

@main.route("/api/students/<int:id>", methods=["DELETE"])
def api_delete_student(id):
    student = Student.query.get_or_404(id)
    db.session.delete(student)
    db.session.commit()
    return jsonify({"message": f"Student {id} deleted successfully."})
