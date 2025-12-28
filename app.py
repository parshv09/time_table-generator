from flask import Flask
from config import Config
from models import db
from routes.department import department_bp 
from routes.class_api import class_bp

from routes.subject import subject_bp
from routes.faculty import faculty_bp
from flask import render_template, request, redirect, url_for
from models import db, Department, Class, Subject, Faculty, Batch
import random
from models import TimeSlot, Subject, Timetable

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)
app.register_blueprint(department_bp)
app.register_blueprint(class_bp)
app.register_blueprint(subject_bp)
app.register_blueprint(faculty_bp)
with app.app_context():
    db.create_all()


@app.route("/")
def dashboard():
    return render_template("index.html")


@app.route("/add-department", methods=["GET", "POST"])
def add_department_ui():
    if request.method == "POST":
        dept = Department(name=request.form["name"])
        db.session.add(dept)
        db.session.commit()
        return redirect(url_for("dashboard"))
    return render_template("add_department.html")


@app.route("/add-class", methods=["GET", "POST"])
def add_class_ui():
    if request.method == "POST":
        new_class = Class(
            department_id=request.form["department_id"],
            year=request.form["year"],
            division=request.form["division"]
        )
        db.session.add(new_class)
        db.session.commit()

        # Auto create batches
        for b in ["TB1", "TB2", "TB3"]:
            db.session.add(Batch(batch_name=b, class_id=new_class.id))
        db.session.commit()

        return redirect(url_for("dashboard"))
    return render_template("add_class.html")


@app.route("/add-subject", methods=["GET", "POST"])
def add_subject_ui():
    if request.method == "POST":
        subject = Subject(
            subject_code=request.form["subject_code"],
            subject_name=request.form["subject_name"],
            lecture_hours_per_week=request.form["lecture_hours"],
            practical_hours_per_week=request.form["practical_hours"],
            class_id=request.form["class_id"]
        )
        db.session.add(subject)
        db.session.commit()
        return redirect(url_for("dashboard"))
    return render_template("add_subject.html")


@app.route("/add-faculty", methods=["GET", "POST"])
def add_faculty_ui():
    if request.method == "POST":
        faculty = Faculty(
            name=request.form["name"],
            department_id=request.form["department_id"]
        )
        db.session.add(faculty)
        db.session.commit()
        return redirect(url_for("dashboard"))
    return render_template("add_faculty.html")

@app.route("/generate-timetable/<int:class_id>")
def generate_dummy_timetable(class_id):

    # Delete old timetable for this class
    Timetable.query.filter_by(class_id=class_id).delete()
    db.session.commit()

    # Fetch lecture slots only
    slots = TimeSlot.query.filter_by(slot_type="LECTURE").all()

    # Fetch subjects
    subjects = Subject.query.filter_by(class_id=class_id).all()
    subject_names = [s.subject_name for s in subjects]

    if not subject_names:
        return "No subjects found for this class"

    # Random assignment
    for slot in slots:
        subject = random.choice(subject_names)

        tt = Timetable(
            class_id=class_id,
            day=slot.day,
            start_time=slot.start_time,
            end_time=slot.end_time,
            subject_name=subject
        )
        db.session.add(tt)

    db.session.commit()
    return "Dummy timetable generated successfully"

@app.route("/view-timetable/<int:class_id>")
def view_timetable(class_id):
    timetable = Timetable.query.filter_by(class_id=class_id).all()
    return render_template("view_timetable.html", timetable=timetable)


if __name__ == "__main__":
    app.run(debug=True)
