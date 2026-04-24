from flask import Blueprint, request, jsonify
from marshmallow import ValidationError
from sqlalchemy.exc import IntegrityError
from app import db
from app.models import WorkoutExercise, Workout, Exercise
from app.schemas import WorkoutExerciseSchema

workout_exercise_bp = Blueprint("workout_exercises", __name__)
we_schema = WorkoutExerciseSchema()


# ── POST add an exercise to a workout ─────────────────────────────────────────
@workout_exercise_bp.route("/", methods=["POST"])
def add_exercise_to_workout():
    data = request.get_json()
    if not data:
        return jsonify({"error": "No data provided"}), 400

    # Schema validation
    try:
        validated = we_schema.load(data)
    except ValidationError as e:
        return jsonify({"errors": e.messages}), 422

    # Verify both workout and exercise exist
    workout = Workout.query.get(validated["workout_id"])
    if not workout:
        return jsonify({"error": "Workout not found"}), 404

    exercise = Exercise.query.get(validated["exercise_id"])
    if not exercise:
        return jsonify({"error": "Exercise not found"}), 404

    # Model validation + unique constraint check
    try:
        we = WorkoutExercise(**validated)
        db.session.add(we)
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        return jsonify({"error": "This exercise is already in the workout"}), 422
    except ValueError as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 422

    return jsonify(we_schema.dump(we)), 201


# ── DELETE remove a workout_exercise entry ─────────────────────────────────────
@workout_exercise_bp.route("/<int:we_id>", methods=["DELETE"])
def delete_workout_exercise(we_id):
    we = WorkoutExercise.query.get(we_id)
    if not we:
        return jsonify({"error": "WorkoutExercise not found"}), 404

    db.session.delete(we)
    db.session.commit()
    return jsonify({"message": "Exercise removed from workout"}), 200