from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Department(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)

class Class(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    year = db.Column(db.String(10), nullable=False)
    division = db.Column(db.String(5), nullable=False)
    department_id = db.Column(db.Integer, db.ForeignKey('department.id'))

class Batch(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    batch_name = db.Column(db.String(10))
    class_id = db.Column(db.Integer, db.ForeignKey('class.id'))

class Subject(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    subject_code = db.Column(db.String(20))
    subject_name = db.Column(db.String(50))
    lecture_hours_per_week = db.Column(db.Integer)
    practical_hours_per_week = db.Column(db.Integer)
    class_id = db.Column(db.Integer, db.ForeignKey('class.id'))

class Faculty(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50))
    department_id = db.Column(db.Integer, db.ForeignKey('department.id'))

class TimeSlot(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    day = db.Column(db.String(15))
    start_time = db.Column(db.String(10))
    end_time = db.Column(db.String(10))
    slot_type = db.Column(db.String(10))  # LECTURE / BREAK

class Timetable(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    class_id = db.Column(db.Integer)
    day = db.Column(db.String(15))
    start_time = db.Column(db.String(10))
    end_time = db.Column(db.String(10))
    subject_name = db.Column(db.String(50))
