from django.contrib.auth import get_user_model
from core.exceptions import PermissionError

User = get_user_model()


def is_admin(user: User) -> bool:
    """Check if user is admin/staff"""
    return user.is_staff or user.is_superuser


def is_owner_or_admin(user: User, resource_user: User) -> bool:
    """Check if user owns the resource or is admin"""
    return user == resource_user or is_admin(user)


def require_admin(user: User):
    """Decorator/function to require admin permissions"""
    if not is_admin(user):
        raise PermissionError("Admin access required")


def require_owner_or_admin(user: User, resource_user: User):
    """Require user to own resource or be admin"""
    if not is_owner_or_admin(user, resource_user):
        raise PermissionError("Access denied")


# Example usage in API endpoints:
"""
@router.get("/admin/users", auth=AuthBearer())
def list_all_users(request):
    require_admin(request.auth)
    return User.objects.all()
"""
