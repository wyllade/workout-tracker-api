from flask import Blueprint, request
from app.models import db, WorkoutExercise

we_bp = Blueprint("workout_exercises", __name__)

@we_bp.route("/<int:workout_id>/exercises/<int:exercise_id>", methods=["POST"])
def add_exercise(workout_id, exercise_id):
    data = request.json

    new = WorkoutExercise(
        workout_id=workout_id,
        exercise_id=exercise_id,
        reps=data.get("reps"),
        sets=data.get("sets"),
        duration_seconds=data.get("duration_seconds")
    )

    db.session.add(new)
    db.session.commit()

    return {"message": "Exercise added to workout"}, 201