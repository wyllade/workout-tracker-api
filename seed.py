from app import create_app, db
from app.models import Workout, Exercise, WorkoutExercise
from datetime import date, timedelta

app = create_app()


def seed():
    with app.app_context():
        # Drop and recreate — prevents duplicate data on re-run
        db.drop_all()
        db.create_all()

        print("Seeding exercises...")

        exercises = [
            Exercise(name="Bench Press", muscle_group="chest",
                     description="Barbell bench press for chest strength"),
            Exercise(name="Pull Up", muscle_group="back",
                     description="Bodyweight pull up for back width"),
            Exercise(name="Squat", muscle_group="legs",
                     description="Barbell squat for leg strength"),
            Exercise(name="Overhead Press", muscle_group="shoulders",
                     description="Barbell press for shoulder strength"),
            Exercise(name="Plank", muscle_group="core",
                     description="Static hold for core stability"),
            Exercise(name="Bicep Curl", muscle_group="arms",
                     description="Dumbbell curl for bicep size"),
            Exercise(name="Treadmill Run", muscle_group="cardio",
                     description="Steady state cardio"),
        ]

        db.session.add_all(exercises)
        db.session.commit()
        print(f"  Created {len(exercises)} exercises.")

        print("Seeding workouts...")

        workouts = [
            Workout(
                name="Monday Push",
                date=date.today() - timedelta(days=1),
                duration_minutes=60,
                notes="Focus on chest and shoulders"
            ),
            Workout(
                name="Wednesday Pull",
                date=date.today() - timedelta(days=3),
                duration_minutes=45,
                notes="Back and biceps"
            ),
            Workout(
                name="Friday Legs",
                date=date.today() - timedelta(days=5),
                duration_minutes=75,
                notes="Squats and accessory work"
            ),
        ]

        db.session.add_all(workouts)
        db.session.commit()
        print(f"  Created {len(workouts)} workouts.")

        print("Seeding workout_exercises...")

        workout_exercises = [
            # Monday Push
            WorkoutExercise(workout_id=workouts[0].id, exercise_id=exercises[0].id,
                            sets=4, reps=8),   # Bench Press
            WorkoutExercise(workout_id=workouts[0].id, exercise_id=exercises[3].id,
                            sets=3, reps=10),  # Overhead Press
            WorkoutExercise(workout_id=workouts[0].id, exercise_id=exercises[4].id,
                            sets=3, duration_seconds=60),  # Plank

            # Wednesday Pull
            WorkoutExercise(workout_id=workouts[1].id, exercise_id=exercises[1].id,
                            sets=4, reps=8),   # Pull Up
            WorkoutExercise(workout_id=workouts[1].id, exercise_id=exercises[5].id,
                            sets=3, reps=12),  # Bicep Curl

            # Friday Legs
            WorkoutExercise(workout_id=workouts[2].id, exercise_id=exercises[2].id,
                            sets=5, reps=5),   # Squat
            WorkoutExercise(workout_id=workouts[2].id, exercise_id=exercises[6].id,
                            sets=1, duration_seconds=1800),  # Treadmill 30 min
        ]

        db.session.add_all(workout_exercises)
        db.session.commit()
        print(f"  Created {len(workout_exercises)} workout_exercises.")

        print("\nSeeded successfully!")


if __name__ == "__main__":
    seed()