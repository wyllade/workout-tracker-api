from . import db
from sqlalchemy.orm import validates

class Exercise(db.Model):
    __tablename__ = "exercises"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False, unique=True)  # TABLE CONSTRAINT
    category = db.Column(db.String, nullable=False)
    equipment_needed = db.Column(db.Boolean, nullable=False)

    # Relationships
    workout_exercises = db.relationship("WorkoutExercise", back_populates="exercise", cascade="all, delete-orphan")
    workouts = db.relationship("Workout", secondary="workout_exercises", back_populates="exercises")

    # MODEL VALIDATIONS
    @validates("name")
    def validate_name(self, key, value):
        if len(value) < 2:
            raise ValueError("Name must be at least 2 characters")
        return value

    @validates("category")
    def validate_category(self, key, value):
        allowed = ["strength", "cardio", "flexibility"]
        if value.lower() not in allowed:
            raise ValueError(f"Category must be one of {allowed}")
        return value