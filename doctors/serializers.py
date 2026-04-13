from rest_framework import serializers
from doctors.models import Doctor
from common.validators import validate_phone, validate_positive_integer


class DoctorSerializer(serializers.ModelSerializer):
    """Serializer for doctor model detail view."""
    class Meta:
        model = Doctor
        fields = [
            'id', 'name', 'email', 'phone', 'specialization',
            'license_number', 'experience_years', 'address',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


class DoctorCreateUpdateSerializer(serializers.ModelSerializer):
    """Serializer for creating and updating doctor."""
    class Meta:
        model = Doctor
        fields = [
            'name', 'email', 'phone', 'specialization',
            'license_number', 'experience_years', 'address'
        ]

    def validate_name(self, value):
        """Validate doctor name is not empty."""
        if not value or not value.strip():
            raise serializers.ValidationError("Doctor name cannot be empty.")
        return value.strip()

    def validate_email(self, value):
        """Validate email format and uniqueness."""
        if not value or not value.strip():
            raise serializers.ValidationError("Email is required.")
        value = value.lower().strip()

        # Check uniqueness
        queryset = Doctor.objects.filter(email=value)
        # Exclude current instance if updating
        if self.instance:
            queryset = queryset.exclude(pk=self.instance.pk)
        if queryset.exists():
            raise serializers.ValidationError("A doctor with this email already exists.")

        return value

    def validate_phone(self, value):
        """Validate phone number."""
        if value:
            validate_phone(value)
        return value

    def validate_license_number(self, value):
        """Validate license number uniqueness."""
        if not value or not value.strip():
            raise serializers.ValidationError("License number is required.")
        value = value.strip()

        # Check uniqueness
        queryset = Doctor.objects.filter(license_number=value)
        # Exclude current instance if updating
        if self.instance:
            queryset = queryset.exclude(pk=self.instance.pk)
        if queryset.exists():
            raise serializers.ValidationError("A doctor with this license number already exists.")

        return value

    def validate_specialization(self, value):
        """Validate specialization is not empty."""
        if not value or not value.strip():
            raise serializers.ValidationError("Specialization is required.")
        return value.strip()

    def validate_experience_years(self, value):
        """Validate experience years is non-negative."""
        validate_positive_integer(value)
        return value

