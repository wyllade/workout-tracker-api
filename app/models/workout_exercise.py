from app import db
from sqlalchemy.orm import validates


class WorkoutExercise(db.Model):
    __tablename__ = "workout_exercises"

    # ── Table Constraints ──────────────────────────────────────────────────────
    # Composite unique constraint — same exercise can't be added twice to a workout
    __table_args__ = (
        db.UniqueConstraint("workout_id", "exercise_id", name="uq_workout_exercise"),
    )

    id = db.Column(db.Integer, primary_key=True)
    sets = db.Column(db.Integer, nullable=False, default=1)   # Table constraint: not null
    reps = db.Column(db.Integer)                              # Optional (e.g., cardio has duration instead)
    duration_seconds = db.Column(db.Integer)                  # Optional alternative to reps

    # Foreign keys
    workout_id = db.Column(
        db.Integer, db.ForeignKey("workouts.id", ondelete="CASCADE"), nullable=False
    )
    exercise_id = db.Column(
        db.Integer, db.ForeignKey("exercises.id", ondelete="CASCADE"), nullable=False
    )

    # ── Relationships ──────────────────────────────────────────────────────────
    workout = db.relationship("Workout", back_populates="workout_exercises")
    exercise = db.relationship("Exercise", back_populates="workout_exercises")

    # ── Model Validations ──────────────────────────────────────────────────────
    @validates("sets")
    def validate_sets(self, key, value):
        if value < 1:
            raise ValueError("Sets must be at least 1")
        return value

    @validates("reps")
    def validate_reps(self, key, value):
        if value is not None and value < 1:
            raise ValueError("Reps must be at least 1")
        return value

    @validates("duration_seconds")
    def validate_duration_seconds(self, key, value):
        if value is not None and value < 1:
            raise ValueError("Duration must be at least 1 second")
        return value

    def to_dict(self):
        return {
            "id": self.id,
            "workout_id": self.workout_id,
            "exercise_id": self.exercise_id,
            "sets": self.sets,
            "reps": self.reps,
            "duration_seconds": self.duration_seconds,
            "exercise": self.exercise.to_dict() if self.exercise else None,
        }

    def __repr__(self):
        return f"<WorkoutExercise workout={self.workout_id} exercise={self.exercise_id}>"