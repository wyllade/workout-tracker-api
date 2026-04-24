# Workout Tracker API

## Description

A RESTful Flask backend API for a workout tracking application used by personal trainers. The API tracks workouts and their associated exercises with full CRUD support, model/schema validations, and database constraints. Exercises are reusable and can be added to multiple workouts via a join table that tracks sets, reps, or duration.

---

## Tech Stack

- Python 3.8+
- Flask 2.2.2
- Flask-SQLAlchemy 3.0.3
- Flask-Migrate 3.1.0
- Marshmallow 3.20.1

---

## Installation

```bash
# 1. Clone the repository
git clone <your-repo-url>
cd workout-tracker-api

# 2. Install dependencies
pipenv install

# 3. Activate virtual environment
pipenv shell

# 4. Initialize and run migrations
flask db init
flask db migrate -m "initial migration"
flask db upgrade

# 5. Seed the database
python seed.py
```

---

## Running the App

```bash
flask run
# or
python run.py
```

Server runs at `http://127.0.0.1:5000`

---

## API Endpoints

### Workouts

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/workouts/` | Get all workouts |
| GET | `/workouts/<id>` | Get a single workout with its exercises |
| POST | `/workouts/` | Create a new workout |
| DELETE | `/workouts/<id>` | Delete a workout |

#### POST `/workouts/` — Request Body
```json
{
  "name": "Monday Push",
  "date": "2024-04-01",
  "duration_minutes": 60,
  "notes": "Optional notes"
}
```

---

### Exercises

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/exercises/` | Get all exercises |
| GET | `/exercises/<id>` | Get a single exercise |
| POST | `/exercises/` | Create a new exercise |
| DELETE | `/exercises/<id>` | Delete an exercise |

#### POST `/exercises/` — Request Body
```json
{
  "name": "Bench Press",
  "muscle_group": "chest",
  "description": "Optional description"
}
```

Valid `muscle_group` values: `chest`, `back`, `shoulders`, `arms`, `legs`, `core`, `full body`, `cardio`

---

### Workout Exercises (Join Table)

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/workout_exercises/` | Add an exercise to a workout |
| DELETE | `/workout_exercises/<id>` | Remove an exercise from a workout |

#### POST `/workout_exercises/` — Request Body
```json
{
  "workout_id": 1,
  "exercise_id": 2,
  "sets": 4,
  "reps": 8
}
```
> Either `reps` or `duration_seconds` must be provided (not both required, but at least one).

---

## Validations

### Table Constraints
- `workouts.name` — NOT NULL
- `workouts.date` — NOT NULL
- `workouts.duration_minutes` — NOT NULL
- `exercises.name` — NOT NULL + UNIQUE
- `exercises.muscle_group` — NOT NULL
- `workout_exercises.sets` — NOT NULL
- `workout_exercises (workout_id, exercise_id)` — UNIQUE (no duplicate exercise per workout)

### Model Validations (`@validates`)
- `duration_minutes` must be > 0 and ≤ 600
- `date` cannot be in the future
- `name` cannot be blank
- `muscle_group` must be from allowed list
- `sets`, `reps`, `duration_seconds` must be ≥ 1

### Schema Validations (Marshmallow)
- `name` length: 1–100 characters
- `duration_minutes` range: 1–600
- `muscle_group` from allowed list
- Either `reps` or `duration_seconds` must be provided on WorkoutExercise

---

## Project Structure

```
workout-tracker-api/
├── app/
│   ├── __init__.py               # App factory
│   ├── models/
│   │   ├── __init__.py
│   │   ├── workout.py            # Workout model
│   │   ├── exercise.py           # Exercise model
│   │   └── workout_exercise.py   # Join table model
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── workout_routes.py
│   │   ├── exercise_routes.py
│   │   └── workout_exercise_routes.py
│   └── schemas/
│       ├── __init__.py
│       ├── workout_schema.py
│       ├── exercise_schema.py
│       └── workout_exercise_schema.py
├── migrations/
├── seed.py
├── run.py
├── Pipfile
├── .gitignore
└── README.md
```