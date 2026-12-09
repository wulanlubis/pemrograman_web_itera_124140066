from marshmallow import ValidationError
from pyramid.httpexceptions import HTTPBadRequest


def load_json(request, schema):
    """Baca JSON body lalu validasi dengan schema Marshmallow."""
    try:
        payload = request.json_body
    except ValueError:
        raise HTTPBadRequest(json={'errors': {'body': ['Invalid JSON payload']}})
    try:
        return schema.load(payload)
    except ValidationError as err:
        raise HTTPBadRequest(json={'errors': err.messages})