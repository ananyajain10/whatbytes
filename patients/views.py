from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from patients.models import Patient
from patients.serializers import (
    PatientSerializer,
    PatientCreateUpdateSerializer,
    PatientListSerializer
)
from common.permissions import IsPatientOwner



class PatientViewSet(viewsets.ModelViewSet):
    """ViewSet for managing patient records."""
    permission_classes = [permissions.IsAuthenticated, IsPatientOwner]
    serializer_class = PatientSerializer

    def get_queryset(self):
        """Return patients created by the authenticated user."""
        return Patient.objects.filter(created_by=self.request.user)

    def get_serializer_class(self):
        """Return different serializers based on the action."""
        if self.action == 'list':
            return PatientListSerializer
        elif self.action in ['create', 'update', 'partial_update']:
            return PatientCreateUpdateSerializer
        return PatientSerializer

    def perform_create(self, serializer):
        """
        Create a new patient and assign the authenticated user as creator.
        """
        serializer.save(created_by=self.request.user)

    def destroy(self, request, *args, **kwargs):
        """Delete a patient record."""
        patient = self.get_object()
        self.check_object_permissions(request, patient)
        patient.delete()
        return Response(
            {'message': 'Patient deleted successfully.'},
            status=status.HTTP_204_NO_CONTENT
        )
