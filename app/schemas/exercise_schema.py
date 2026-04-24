from marshmallow import Schema, fields, validate, validates, ValidationError

VALID_MUSCLE_GROUPS = [
    "chest", "back", "shoulders", "arms", "legs", "core", "full body", "cardio"
]


class ExerciseSchema(Schema):
    id = fields.Int(dump_only=True)

    # Schema validations
    name = fields.Str(
        required=True,
        validate=validate.Length(min=1, max=100, error="Name must be between 1 and 100 characters")
    )
    muscle_group = fields.Str(required=True)
    description = fields.Str(load_default=None)

    # Custom schema validation: muscle group must be from allowed list
    @validates("muscle_group")
    def validate_muscle_group(self, value):
        if value.lower() not in VALID_MUSCLE_GROUPS:
            raise ValidationError(
                f"muscle_group must be one of: {', '.join(VALID_MUSCLE_GROUPS)}"
            )