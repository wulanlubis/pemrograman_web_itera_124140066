from marshmallow import Schema, fields, validate
from .author import AuthorSchema


class BookSchema(Schema):
    id = fields.Integer(dump_only=True)
    title = fields.String(required=True, validate=validate.Length(min=2, max=150))
    isbn = fields.String(required=True, validate=validate.Length(min=10, max=20))
    price = fields.Float(required=True, validate=validate.Range(min=0.01))
    year = fields.Integer(validate=validate.Range(min=1000, max=2100), allow_none=True)
    is_active = fields.Boolean()
    author_id = fields.Integer(required=True)
    author = fields.Nested(AuthorSchema, only=('id', 'name'), dump_only=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)


class BookUpdateSchema(Schema):
    title = fields.String(validate=validate.Length(min=2, max=150))
    price = fields.Float(validate=validate.Range(min=0.01))
    year = fields.Integer(validate=validate.Range(min=1000, max=2100), allow_none=True)
    is_active = fields.Boolean()
    author_id = fields.Integer()