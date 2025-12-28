from flask import Blueprint, request, jsonify
from models import db, Faculty

faculty_bp = Blueprint("faculty_bp", __name__)

# ➕ Add Faculty
@faculty_bp.route("/faculty", methods=["POST"])
def add_faculty():
    data = request.get_json()

    name = data.get("name")
    department_id = data.get("department_id")

    if not name or not department_id:
        return jsonify({"error": "Faculty name and department are required"}), 400

    faculty = Faculty(
        name=name,
        department_id=department_id
    )

    db.session.add(faculty)
    db.session.commit()

    return jsonify({
        "message": "Faculty added successfully",
        "faculty_id": faculty.id
    })


# 📄 Get All Faculty
@faculty_bp.route("/faculty", methods=["GET"])
def get_faculty():
    faculty_list = Faculty.query.all()

    result = []
    for f in faculty_list:
        result.append({
            "id": f.id,
            "name": f.name,
            "department_id": f.department_id
        })

    return jsonify(result)
    