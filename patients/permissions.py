from rest_framework import permissions


class IsPatientOwner(permissions.BasePermission):
    """
    Permission class to check if user is the owner of the patient.
    """
    def has_object_permission(self, request, view, obj):
        return obj.created_by == request.user
