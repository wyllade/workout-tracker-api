from app import create_app
from app.models import db, Workout, Exercise, WorkoutExercise
from datetime import date

app = create_app()

with app.app_context():
    db.drop_all()
    db.create_all()

    e1 = Exercise(name="Push Ups", category="strength", equipment_needed=False)
    e2 = Exercise(name="Running", category="cardio", equipment_needed=False)

    w1 = Workout(date=date.today(), duration_minutes=30, notes="Morning session")

    db.session.add_all([e1, e2, w1])
    db.session.commit()

    we = WorkoutExercise(workout_id=w1.id, exercise_id=e1.id, reps=15, sets=3)

    db.session.add(we)
    db.session.commit()

    print("Seeded!")