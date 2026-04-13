from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from mappings.models import PatientDoctorMapping
from mappings.serializers import (
    MappingSerializer,
    MappingCreateSerializer,
    MappingListSerializer
)


class PatientDoctorMappingViewSet(viewsets.ModelViewSet):
    """ViewSet for managing patient-doctor mappings."""
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = MappingSerializer

    def get_queryset(self):
        """Return mappings for authenticated user's patients."""
        user = self.request.user
        return PatientDoctorMapping.objects.filter(patient__created_by=user)

    def get_serializer_class(self):
        """Return different serializers based on the action."""
        if self.action == 'create':
            return MappingCreateSerializer
        elif self.action == 'list':
            return MappingListSerializer
        return MappingSerializer

    @action(detail=False, methods=['get'])
    def by_patient(self, request, patient_id=None):
        """Get all doctors assigned to a specific patient."""
        from patients.models import Patient

        try:
            patient = Patient.objects.get(id=patient_id, created_by=request.user)
        except Patient.DoesNotExist:
            return Response(
                {'error': 'Patient not found or you do not have permission to access it.'},
                status=status.HTTP_404_NOT_FOUND
            )

        mappings = PatientDoctorMapping.objects.filter(patient=patient)
        serializer = self.get_serializer(mappings, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def destroy(self, request, *args, **kwargs):
        """Delete a patient-doctor mapping."""
        mapping = self.get_object()
        mapping.delete()
        return Response(
            {'message': 'Mapping deleted successfully.'},
            status=status.HTTP_204_NO_CONTENT
        )
