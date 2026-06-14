from marshmallow import Schema, fields
from .user_schema import UserSchema

class DepartmentSchema(Schema):
    id = fields.UUID(dump_only=True)
    name = fields.String(required=True)
    description = fields.String()
    created_at = fields.DateTime(dump_only=True)

class ComplaintImageSchema(Schema):
    id = fields.UUID(dump_only=True)
    file_path = fields.String(dump_only=True)
    is_evidence = fields.Boolean()
    uploaded_at = fields.DateTime(dump_only=True)

class ComplaintLogSchema(Schema):
    id = fields.UUID(dump_only=True)
    action = fields.String(dump_only=True)
    details = fields.String(dump_only=True)
    timestamp = fields.DateTime(dump_only=True)
    user = fields.Nested(UserSchema(only=("id", "first_name", "last_name", "role")), dump_only=True)

class ComplaintSchema(Schema):
    id = fields.UUID(dump_only=True)
    category = fields.String(required=True)
    description = fields.String(required=True)
    status = fields.String(dump_only=True)
    priority = fields.String(dump_only=True)
    latitude = fields.Float(required=True)
    longitude = fields.Float(required=True)
    address = fields.String()
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)
    
    citizen = fields.Nested(UserSchema(only=("id", "first_name", "last_name", "phone")), dump_only=True)
    assigned_officer = fields.Nested(UserSchema(only=("id", "first_name", "last_name")), dump_only=True)
    department = fields.Nested(DepartmentSchema(only=("id", "name")), dump_only=True)
    images = fields.Nested(ComplaintImageSchema, many=True, dump_only=True)

complaint_schema = ComplaintSchema()
complaints_schema = ComplaintSchema(many=True)
department_schema = DepartmentSchema()
departments_schema = DepartmentSchema(many=True)
