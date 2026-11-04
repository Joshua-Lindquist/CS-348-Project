from django.db.models import ProtectedError
from rest_framework.response import Response
from rest_framework.views import exception_handler

def custom_exception_handler(exc, context):
    if isinstance(exc, ProtectedError):
        return Response(
            {'error': {'status': 409,
                       'message': 'Cannot delete: other records still reference this one.',
                       'details': {}}},
            status=409,
        )
    response = exception_handler(exc, context)
    if response is not None:
        response.data = {'error': {'status': response.status_code,
                                   'message': response.status_text,
                                   'details': response.data}}
    return response