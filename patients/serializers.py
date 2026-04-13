from rest_framework import serializers
from patients.models import Patient
from common.validators import validate_phone, validate_age


class PatientSerializer(serializers.ModelSerializer):
    """Serializer for patient model detail view."""
    created_by_email = serializers.CharField(source='created_by.email', read_only=True)

    class Meta:
        model = Patient
        fields = [
            'id', 'name', 'email', 'phone', 'date_of_birth',
            'gender', 'address', 'medical_history', 'created_by',
            'created_by_email', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_by', 'created_at', 'updated_at']


class PatientCreateUpdateSerializer(serializers.ModelSerializer):
    """Serializer for creating and updating patient."""

    class Meta:
        model = Patient
        fields = [
            'name', 'email', 'phone', 'date_of_birth',
            'gender', 'address', 'medical_history'
        ]

    def validate_name(self, value):
        """Validate patient name is not empty."""
        if not value or not value.strip():
            raise serializers.ValidationError("Patient name cannot be empty.")
        return value.strip()

    def validate_email(self, value):
        """Validate email format."""
        if not value or not value.strip():
            raise serializers.ValidationError("Email is required.")
        return value.lower().strip()

    def validate_phone(self, value):
        """Validate phone number."""
        if value:
            validate_phone(value)
        return value

    def validate_gender(self, value):
        """Validate gender is one of allowed choices."""
        allowed = ['M', 'F', 'O']
        if value not in allowed:
            raise serializers.ValidationError(f"Gender must be one of: {', '.join(allowed)}")
        return value

    def validate_date_of_birth(self, value):
        """Validate date of birth is in past."""
        from datetime import date
        if value > date.today():
            raise serializers.ValidationError("Date of birth cannot be in the future.")
        return value


class PatientListSerializer(serializers.ModelSerializer):
    """Serializer for listing patients."""
    class Meta:
        model = Patient
        fields = [
            'id', 'name', 'email', 'phone', 'gender',
            'created_at', 'updated_at'
        ]
        read_only_fields = fields

