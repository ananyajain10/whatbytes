from django.contrib import admin
from patients.models import Patient


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'gender', 'created_by', 'created_at')
    search_fields = ('name', 'email', 'phone')
    list_filter = ('gender', 'created_at')
    readonly_fields = ('created_at', 'updated_at')

    fieldsets = (
        ('Patient Information', {
            'fields': ('name', 'email', 'phone', 'date_of_birth', 'gender')
        }),
        ('Address & Medical', {
            'fields': ('address', 'medical_history')
        }),
        ('System Fields', {
            'fields': ('created_by', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    ordering = ('-created_at',)
