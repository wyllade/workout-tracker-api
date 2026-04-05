from flask import Blueprint, request, jsonify
from app.models import db, Workout
from app.schemas.workout_schema import WorkoutSchema

workout_bp = Blueprint("workouts", __name__)
schema = WorkoutSchema()
schemas = WorkoutSchema(many=True)

@workout_bp.route("/", methods=["GET"])
def get_workouts():
    workouts = Workout.query.all()
    return schemas.dump(workouts), 200

@workout_bp.route("/<int:id>", methods=["GET"])
def get_workout(id):
    workout = Workout.query.get_or_404(id)
    return schema.dump(workout), 200

@workout_bp.route("/", methods=["POST"])
def create_workout():
    data = request.json
    new = Workout(**data)
    db.session.add(new)
    db.session.commit()
    return schema.dump(new), 201

@workout_bp.route("/<int:id>", methods=["DELETE"])
def delete_workout(id):
    workout = Workout.query.get_or_404(id)
    db.session.delete(workout)
    db.session.commit()
    return {"message": "Deleted"}, 200