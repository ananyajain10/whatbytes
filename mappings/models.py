from django.db import models
from patients.models import Patient
from doctors.models import Doctor


class PatientDoctorMapping(models.Model):
    """Model for mapping patients to doctors."""
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='doctors')
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name='patients')
    assigned_date = models.DateTimeField(auto_now_add=True)
    assignment_reason = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('patient', 'doctor')
        ordering = ['-assigned_date']

    def __str__(self):
        return f"{self.patient.name} - Dr. {self.doctor.name}"
