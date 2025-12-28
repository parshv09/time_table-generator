from flask import Blueprint, request, jsonify
from models import db, Class, Batch

class_bp = Blueprint("class_bp", __name__)

# ➕ Add Class + Auto Create Batches
@class_bp.route("/class", methods=["POST"])
def add_class():
    data = request.get_json()

    department_id = data.get("department_id")
    year = data.get("year")
    division = data.get("division")

    if not department_id or not year or not division:
        return jsonify({"error": "All fields are required"}), 400

    new_class = Class(
        department_id=department_id,
        year=year,
        division=division
    )

    db.session.add(new_class)
    db.session.commit()

    # Auto-create batches
    batches = ["TB1", "TB2", "TB3"]
    for b in batches:
        batch = Batch(batch_name=b, class_id=new_class.id)
        db.session.add(batch)

    db.session.commit()

    return jsonify({
        "message": "Class added successfully",
        "class_id": new_class.id,
        "batches_created": batches
    })


# 📄 View All Classes
@class_bp.route("/class", methods=["GET"])
def get_classes():
    classes = Class.query.all()

    result = []
    for c in classes:
        result.append({
            "id": c.id,
            "department_id": c.department_id,
            "year": c.year,
            "division": c.division
        })

    return jsonify(result)
