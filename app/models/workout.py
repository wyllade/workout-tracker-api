from app import db
from sqlalchemy.orm import validates
from datetime import date


class Workout(db.Model):
    __tablename__ = "workouts"

    # ── Columns ────────────────────────────────────────────────────────────────
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)           # Table constraint: not null
    date = db.Column(db.Date, nullable=False)                  # Table constraint: not null
    duration_minutes = db.Column(db.Integer, nullable=False)   # Table constraint: not null
    notes = db.Column(db.Text)

    # ── Relationships ──────────────────────────────────────────────────────────
    # One workout has many WorkoutExercise join records
    workout_exercises = db.relationship(
        "WorkoutExercise",
        back_populates="workout",
        cascade="all, delete-orphan"
    )
    # Many-to-many convenience accessor through join table
    exercises = db.relationship(
        "Exercise",
        secondary="workout_exercises",
        back_populates="workouts",
        viewonly=True
    )

    # ── Model Validations ──────────────────────────────────────────────────────
    @validates("duration_minutes")
    def validate_duration(self, key, value):
        if value <= 0:
            raise ValueError("Duration must be greater than 0")
        if value > 600:
            raise ValueError("Duration cannot exceed 600 minutes (10 hours)")
        return value

    @validates("date")
    def validate_date(self, key, value):
        if isinstance(value, str):
            from datetime import datetime
            value = datetime.strptime(value, "%Y-%m-%d").date()
        if value > date.today():
            raise ValueError("Date cannot be in the future")
        return value

    @validates("name")
    def validate_name(self, key, value):
        if not value or not value.strip():
            raise ValueError("Workout name cannot be blank")
        return value.strip()

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "date": self.date.isoformat(),
            "duration_minutes": self.duration_minutes,
            "notes": self.notes,
        }

    def __repr__(self):
        return f"<Workout {self.name} on {self.date}>"