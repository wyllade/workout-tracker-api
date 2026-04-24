from app import db
from sqlalchemy.orm import validates

VALID_MUSCLE_GROUPS = [
    "chest", "back", "shoulders", "arms", "legs", "core", "full body", "cardio"
]


class Exercise(db.Model):
    __tablename__ = "exercises"

    # ── Columns ────────────────────────────────────────────────────────────────
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, unique=True)  # Table constraints: not null + unique
    muscle_group = db.Column(db.String(50), nullable=False)        # Table constraint: not null
    description = db.Column(db.Text)

    # ── Relationships ──────────────────────────────────────────────────────────
    workout_exercises = db.relationship(
        "WorkoutExercise",
        back_populates="exercise",
        cascade="all, delete-orphan"
    )
    workouts = db.relationship(
        "Workout",
        secondary="workout_exercises",
        back_populates="exercises",
        viewonly=True
    )

    @validates("name")
    def validate_name(self, key, value):
        if not value or not value.strip():
            raise ValueError("Exercise name cannot be blank")
        return value.strip()

    @validates("muscle_group")
    def validate_muscle_group(self, key, value):
        if value.lower() not in VALID_MUSCLE_GROUPS:
            raise ValueError(
                f"muscle_group must be one of: {', '.join(VALID_MUSCLE_GROUPS)}"
            )
        return value.lower()

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "muscle_group": self.muscle_group,
            "description": self.description,
        }

    def __repr__(self):
        return f"<Exercise {self.name}>"