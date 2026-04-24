from marshmallow import Schema, fields, validate, validates_schema, ValidationError


class WorkoutExerciseSchema(Schema):
    id = fields.Int(dump_only=True)

    # Schema validations
    workout_id = fields.Int(required=True)
    exercise_id = fields.Int(required=True)
    sets = fields.Int(
        load_default=1,
        validate=validate.Range(min=1, error="Sets must be at least 1")
    )
    reps = fields.Int(
        load_default=None,
        validate=validate.Range(min=1, error="Reps must be at least 1"),
        allow_none=True
    )
    duration_seconds = fields.Int(
        load_default=None,
        validate=validate.Range(min=1, error="Duration must be at least 1 second"),
        allow_none=True
    )

    # Nested read-only field for displaying exercise info on GET
    exercise = fields.Nested("ExerciseSchema", dump_only=True)

    # Cross-field schema validation: must supply either reps OR duration, not neither
    @validates_schema
    def validate_reps_or_duration(self, data, **kwargs):
        reps = data.get("reps")
        duration = data.get("duration_seconds")
        if reps is None and duration is None:
            raise ValidationError(
                "Either reps or duration_seconds must be provided.",
                field_name="reps"
            )