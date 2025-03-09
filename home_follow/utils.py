from functools import wraps
from django.http import JsonResponse
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import AccessToken
from django.contrib.auth import get_user_model

User = get_user_model()


def jwt_required(view_func):
    """Custom decorator to check JWT token in request headers."""

    @wraps(view_func)
    def wrapped_view(request, *args, **kwargs):
        auth_header = request.headers.get('Authorization', None)

        if not auth_header or not auth_header.startswith('Bearer '):
            return JsonResponse({'error': 'Authentication credentials were not provided'}, status=401)

        token_str = auth_header.split(' ')[1]

        try:
            token = AccessToken(token_str)  # Decode the JWT token
            user_id = token['user_id']
            user = User.objects.get(id=user_id)
            request.user = user  # Attach user to request
        except Exception as e:
            return Response({'error': 'Invalid or expired token'}, status=401)

        return view_func(request, *args, **kwargs)

    return wrapped_view
