from django.contrib import admin
from mappings.models import PatientDoctorMapping


@admin.register(PatientDoctorMapping)
class PatientDoctorMappingAdmin(admin.ModelAdmin):
    list_display = ('patient', 'doctor', 'assigned_date', 'created_at')
    search_fields = ('patient__name', 'doctor__name')
    list_filter = ('assigned_date', 'created_at')
    readonly_fields = ('assigned_date', 'created_at')

    fieldsets = (
        ('Assignment', {
            'fields': ('patient', 'doctor')
        }),
        ('Details', {
            'fields': ('assignment_reason',)
        }),
        ('System Fields', {
            'fields': ('assigned_date', 'created_at'),
            'classes': ('collapse',)
        }),
    )

    ordering = ('-assigned_date',)
