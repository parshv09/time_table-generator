from flask import Blueprint, request, jsonify
from models import db, Subject

subject_bp = Blueprint("subject_bp", __name__)

# ➕ Add Subject
@subject_bp.route("/subject", methods=["POST"])
def add_subject():
    data = request.get_json()

    subject_code = data.get("subject_code")
    subject_name = data.get("subject_name")
    lecture_hours = data.get("lecture_hours_per_week")
    practical_hours = data.get("practical_hours_per_week")
    class_id = data.get("class_id")

    if not all([subject_code, subject_name, class_id]):
        return jsonify({"error": "Required fields missing"}), 400

    subject = Subject(
        subject_code=subject_code,
        subject_name=subject_name,
        lecture_hours_per_week=lecture_hours,
        practical_hours_per_week=practical_hours,
        class_id=class_id
    )

    db.session.add(subject)
    db.session.commit()

    return jsonify({
        "message": "Subject added successfully",
        "subject_id": subject.id
    })


# 📄 Get Subjects by Class
@subject_bp.route("/subject/<int:class_id>", methods=["GET"])
def get_subjects(class_id):
    subjects = Subject.query.filter_by(class_id=class_id).all()

    result = []
    for s in subjects:
        result.append({
            "id": s.id,
            "subject_code": s.subject_code,
            "subject_name": s.subject_name,
            "lecture_hours_per_week": s.lecture_hours_per_week,
            "practical_hours_per_week": s.practical_hours_per_week
        })

    return jsonify(result)
