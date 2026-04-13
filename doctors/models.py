from django.db import models


class Doctor(models.Model):
    """Doctor model for managing doctor information."""
    name = models.CharField(max_length=255)
    email = models.EmailField(max_length=255, unique=True)
    phone = models.CharField(max_length=20)
    specialization = models.CharField(max_length=255)
    license_number = models.CharField(max_length=100, unique=True)
    experience_years = models.IntegerField()
    address = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Dr. {self.name} ({self.specialization})"

    class Meta:
        ordering = ['-created_at']
