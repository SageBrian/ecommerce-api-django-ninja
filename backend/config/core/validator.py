import re
from typing import Any
from core.exceptions import ValidationError


def validate_email(email: str) -> str:
    """Validate email format"""
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
