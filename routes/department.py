from flask import Blueprint, request, jsonify
from models import db, Department

department_bp = Blueprint("department_bp", __name__)

# ➕ Add Department
@department_bp.route("/department", methods=["POST"])
def add_department():
    data = request.get_json()

    name = data.get("name")

    if not name:
        return jsonify({"error": "Department name is required"}), 400

    department = Department(name=name)
    db.session.add(department)
    db.session.commit()

    return jsonify({
        "message": "Department added successfully",
        "department_id": department.id
    })


# 📄 Get All Departments
@department_bp.route("/department", methods=["GET"])
def get_departments():
    departments = Department.query.all()

    result = []
    for d in departments:
        result.append({
            "id": d.id,
            "name": d.name
        })

    return jsonify(result)
