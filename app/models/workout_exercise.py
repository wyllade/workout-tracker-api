from . import db
from sqlalchemy.orm import validates
from datetime import date

class Workout(db.Model):
    __tablename__ = "workouts"

    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.Date, nullable=False)
    duration_minutes = db.Column(db.Integer, nullable=False)
    notes = db.Column(db.Text)

    # Relationships
    workout_exercises = db.relationship("WorkoutExercise", back_populates="workout", cascade="all, delete-orphan")
    exercises = db.relationship("Exercise", secondary="workout_exercises", back_populates="workouts")

    # MODEL VALIDATIONS
    @validates("duration_minutes")
    def validate_duration(self, key, value):
        if value <= 0:
            raise ValueError("Duration must be greater than 0")
        return value

    @validates("date")
    def validate_date(self, key, value):
        if value > date.today():
            raise ValueError("Date cannot be in the future")
        return value