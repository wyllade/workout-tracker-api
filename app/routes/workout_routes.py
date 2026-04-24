from flask import Blueprint, request, jsonify
from marshmallow import ValidationError
from app import db
from app.models import Workout
from app.schemas import WorkoutSchema

workout_bp = Blueprint("workouts", __name__)
workout_schema = WorkoutSchema()
workouts_schema = WorkoutSchema(many=True)


# ── GET all workouts ───────────────────────────────────────────────────────────
@workout_bp.route("/", methods=["GET"])
def get_workouts():
    workouts = Workout.query.order_by(Workout.date.desc()).all()
    return jsonify(workouts_schema.dump(workouts)), 200


# ── GET single workout with its exercises ─────────────────────────────────────
@workout_bp.route("/<int:workout_id>", methods=["GET"])
def get_workout(workout_id):
    workout = Workout.query.get(workout_id)
    if not workout:
        return jsonify({"error": "Workout not found"}), 404

    data = workout_schema.dump(workout)
    # Include the exercises nested in the response
    data["exercises"] = [we.to_dict() for we in workout.workout_exercises]
    return jsonify(data), 200


# ── POST create workout ────────────────────────────────────────────────────────
@workout_bp.route("/", methods=["POST"])
def create_workout():
    data = request.get_json()
    if not data:
        return jsonify({"error": "No data provided"}), 400

    # Schema validation
    try:
        validated = workout_schema.load(data)
    except ValidationError as e:
        return jsonify({"errors": e.messages}), 422

    # Model validation (via @validates decorators)
    try:
        workout = Workout(**validated)
        db.session.add(workout)
        db.session.commit()
    except ValueError as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 422

    return jsonify(workout_schema.dump(workout)), 201


# ── DELETE workout ─────────────────────────────────────────────────────────────
@workout_bp.route("/<int:workout_id>", methods=["DELETE"])
def delete_workout(workout_id):
    workout = Workout.query.get(workout_id)
    if not workout:
        return jsonify({"error": "Workout not found"}), 404

    db.session.delete(workout)
    db.session.commit()
    return jsonify({"message": "Workout deleted successfully"}), 200