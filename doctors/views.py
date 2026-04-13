from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from doctors.models import Doctor
from doctors.serializers import DoctorSerializer, DoctorCreateUpdateSerializer


class DoctorViewSet(viewsets.ModelViewSet):
    """ViewSet for managing doctor records."""
    queryset = Doctor.objects.all()
    serializer_class = DoctorSerializer

    def get_permissions(self):
        """
        List and retrieve are public, but create/update/delete require authentication.
        """
        if self.action in ['list', 'retrieve']:
            permission_classes = [permissions.AllowAny]
        else:
            permission_classes = [permissions.IsAuthenticated]
        return [permission() for permission in permission_classes]

    def get_serializer_class(self):
        """Return different serializers based on the action."""
        if self.action in ['create', 'update', 'partial_update']:
            return DoctorCreateUpdateSerializer
        return DoctorSerializer

    def destroy(self, request, *args, **kwargs):
        """Delete a doctor record."""
        doctor = self.get_object()
        doctor.delete()
        return Response(
            {'message': 'Doctor deleted successfully.'},
            status=status.HTTP_204_NO_CONTENT
        )
