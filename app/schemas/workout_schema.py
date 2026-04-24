from marshmallow import Schema, fields, validate, validates, ValidationError
from datetime import date


class WorkoutSchema(Schema):
    id = fields.Int(dump_only=True)

    # Schema validations
    name = fields.Str(
        required=True,
        validate=validate.Length(min=1, max=100, error="Name must be between 1 and 100 characters")
    )
    date = fields.Date(required=True)
    duration_minutes = fields.Int(
        required=True,
        validate=validate.Range(min=1, max=600, error="Duration must be between 1 and 600 minutes")
    )
    notes = fields.Str(load_default=None)

    # Custom schema validation: date cannot be in the future
    @validates("date")
    def validate_date(self, value):
        if value > date.today():
            raise ValidationError("Date cannot be in the future.")