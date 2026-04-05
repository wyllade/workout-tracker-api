from marshmallow import Schema, fields, validates, ValidationError

class ExerciseSchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str(required=True)
    category = fields.Str(required=True)
    equipment_needed = fields.Bool(required=True)

    @validates("name")
    def validate_name(self, value):
        if len(value) < 2:
            raise ValidationError("Name too short")

    @validates("category")
    def validate_category(self, value):
        allowed = ["strength", "cardio", "flexibility"]
        if value.lower() not in allowed:
            raise ValidationError("Invalid category")