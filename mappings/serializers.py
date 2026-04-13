from rest_framework import serializers
from mappings.models import PatientDoctorMapping
from patients.serializers import PatientListSerializer
from doctors.serializers import DoctorSerializer


class MappingSerializer(serializers.ModelSerializer):
    """Serializer for mapping detail view with nested patient and doctor details."""
    patient_details = PatientListSerializer(source='patient', read_only=True)
    doctor_details = DoctorSerializer(source='doctor', read_only=True)

    class Meta:
        model = PatientDoctorMapping
        fields = [
            'id', 'patient', 'doctor', 'patient_details', 'doctor_details',
            'assigned_date', 'assignment_reason', 'created_at'
        ]
        read_only_fields = ['id', 'assigned_date', 'created_at']


class MappingCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating patient-doctor mappings."""
    class Meta:
        model = PatientDoctorMapping
        fields = ['patient', 'doctor', 'assignment_reason']

    def validate_patient(self, value):
        """Validate patient exists and belongs to authenticated user."""
        request = self.context.get('request')
        if value.created_by != request.user:
            raise serializers.ValidationError(
                'You can only assign doctors to your own patients.'
            )
        return value

    def validate(self, data):
        """Check if mapping already exists (duplicate prevention)."""
        patient = data['patient']
        doctor = data['doctor']

        if PatientDoctorMapping.objects.filter(patient=patient, doctor=doctor).exists():
            raise serializers.ValidationError(
                'This doctor is already assigned to this patient.'
            )

        return data


class MappingListSerializer(serializers.ModelSerializer):
    """Lightweight serializer for listing mappings."""
    patient_name = serializers.CharField(source='patient.name', read_only=True)
    doctor_name = serializers.CharField(source='doctor.name', read_only=True)
    doctor_specialization = serializers.CharField(source='doctor.specialization', read_only=True)

    class Meta:
        model = PatientDoctorMapping
        fields = [
            'id', 'patient', 'patient_name', 'doctor', 'doctor_name',
            'doctor_specialization', 'assigned_date', 'assignment_reason'
        ]
        read_only_fields = fields

