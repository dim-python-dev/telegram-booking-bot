import re

def validate_phone(phone: str) -> bool:
    """
    Validate the phone number format.
    The phone number should start with a '+' followed by 10 to 15 digits.
    """
    pattern = r"^\+\d{10,15}$"
    return bool(re.match(pattern, phone))