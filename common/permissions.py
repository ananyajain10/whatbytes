from rest_framework import permissions


class IsPatientOwner(permissions.BasePermission):
    """
    Custom permission to check if a user is the owner of a patient record.
    Only allows the user who created the patient to view, edit, or delete it.
    """

    def has_object_permission(self, request, view, obj):
        return obj.created_by == request.user
