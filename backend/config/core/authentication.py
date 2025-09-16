from ninja.security import HttpBearer
from django.contrib.auth import get_user_model
from core.exceptions import APIException

User = get_user_model()


class AuthBearer(HttpBearer):
    """
    Simple token-based authentication for development.
    In production, replace with JWT tokens using libraries like PyJWT.
    """

    def authenticate(self, request, token):
        # Simple token authentication - replace with JWT in production
        try:
            user_id = int(token)
            user = User.objects.get(id=user_id)
            return user
        except (ValueError, User.DoesNotExist):
            raise APIException("Invalid token", status_code=401)


# Example of what you'd add for JWT authentication:
"""
import jwt
from django.conf import settings

class JWTAuth(HttpBearer):
    def authenticate(self, request, token):
        try:
            payload = jwt.decode(token, settings.SECRET_KEY, algorithms=['HS256'])
            user = User.objects.get(id=payload['user_id'])
            return user
        except (jwt.InvalidTokenError, User.DoesNotExist):
            raise APIException("Invalid token", status_code=401)
"""
