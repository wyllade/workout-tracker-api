from flask import Blueprint, request, jsonify
from marshmallow import ValidationError
from app import db
from app.models import Exercise
from app.schemas import ExerciseSchema

exercise_bp = Blueprint("exercises", __name__)
exercise_schema = ExerciseSchema()
exercises_schema = ExerciseSchema(many=True)


# ── GET all exercises ──────────────────────────────────────────────────────────
@exercise_bp.route("/", methods=["GET"])
def get_exercises():
    exercises = Exercise.query.order_by(Exercise.name).all()
    return jsonify(exercises_schema.dump(exercises)), 200


# ── GET single exercise ────────────────────────────────────────────────────────
@exercise_bp.route("/<int:exercise_id>", methods=["GET"])
def get_exercise(exercise_id):
    exercise = Exercise.query.get(exercise_id)
    if not exercise:
        return jsonify({"error": "Exercise not found"}), 404
    return jsonify(exercise_schema.dump(exercise)), 200


# ── POST create exercise ───────────────────────────────────────────────────────
@exercise_bp.route("/", methods=["POST"])
def create_exercise():
    data = request.get_json()
    if not data:
        return jsonify({"error": "No data provided"}), 400

    # Schema validation
    try:
        validated = exercise_schema.load(data)
    except ValidationError as e:
        return jsonify({"errors": e.messages}), 422

    # Check for duplicate name
    if Exercise.query.filter_by(name=validated["name"]).first():
        return jsonify({"error": "An exercise with that name already exists"}), 422

    # Model validation (via @validates decorators)
    try:
        exercise = Exercise(**validated)
        db.session.add(exercise)
        db.session.commit()
    except ValueError as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 422

    return jsonify(exercise_schema.dump(exercise)), 201


# ── DELETE exercise ────────────────────────────────────────────────────────────
@exercise_bp.route("/<int:exercise_id>", methods=["DELETE"])
def delete_exercise(exercise_id):
    exercise = Exercise.query.get(exercise_id)
    if not exercise:
        return jsonify({"error": "Exercise not found"}), 404

    db.session.delete(exercise)
    db.session.commit()
    return jsonify({"message": "Exercise deleted successfully"}), 200