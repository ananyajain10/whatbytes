from rest_framework import serializers
import re


def validate_phone(phone):
    """
    Validate phone number format.
    Must be at least 10 digits.
    """
    # Remove common formatting characters
    clean_phone = re.sub(r'[\s\-\(\)\.]+', '', phone)
    if not clean_phone.isdigit() or len(clean_phone) < 10:
        raise serializers.ValidationError(
            "Phone number must contain at least 10 digits."
        )
    return phone


def validate_positive_integer(value):
    """Validate that value is a positive integer."""
    if value < 0:
        raise serializers.ValidationError("This field must be a positive integer.")
    return value


def validate_age(age):
    """Validate age is within reasonable bounds."""
    if age < 0 or age > 150:
        raise serializers.ValidationError(
            "Age must be between 0 and 150."
        )
    return age
