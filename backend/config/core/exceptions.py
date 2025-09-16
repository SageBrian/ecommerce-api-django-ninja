from ninja import NinjaAPI


class APIException(Exception):
    """
    Custom exception for API errors.
    Provides consistent error responses across the entire API.
    """

    def __init__(self, message: str, status_code: int = 400):
        self.message = message
        self.status_code = status_code
        super().__init__(self.message)


class ValidationError(APIException):
    """Specific exception for validation errors"""

    def __init__(self, message: str):
        super().__init__(message, status_code=422)


class NotFoundError(APIException):
    """Specific exception for not found errors"""

    def __init__(self, message: str = "Resource not found"):
        super().__init__(message, status_code=404)


class PermissionError(APIException):
    """Specific exception for permission errors"""

    def __init__(self, message: str = "Permission denied"):
        super().__init__(message, status_code=403)


def add_exception_handlers(api: NinjaAPI):
    """
    Registers global exception handlers for the API.
    Call this in your main urls.py after creating the NinjaAPI instance.
    """

    @api.exception_handler(APIException)
    def api_exception_handler(request, exc):
        return api.create_response(
            request, {"error": exc.message}, status=exc.status_code
        )
