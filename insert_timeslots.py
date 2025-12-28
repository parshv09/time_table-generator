from app import app
from models import db, TimeSlot

days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]

slots = [
    ("09:40", "10:40", "LECTURE"),
    ("10:40", "11:40", "LECTURE"),
    ("11:40", "12:40", "LECTURE"),
    ("12:40", "13:10", "BREAK"),
    ("13:10", "14:10", "LECTURE"),
    ("14:10", "15:10", "LECTURE"),
    ("15:10", "15:20", "BREAK"),
    ("15:20", "16:20", "LECTURE"),
    ("16:20", "17:20", "LECTURE")
]

with app.app_context():
    for day in days:
        for start, end, slot_type in slots:
            ts = TimeSlot(
                day=day,
                start_time=start,
                end_time=end,
                slot_type=slot_type
            )
            db.session.add(ts)

    db.session.commit()
    print("Time slots inserted successfully")
