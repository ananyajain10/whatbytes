from django.contrib import admin
from doctors.models import Doctor


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'specialization', 'license_number', 'experience_years', 'created_at')
    search_fields = ('name', 'email', 'license_number', 'specialization')
    list_filter = ('specialization', 'created_at')
    readonly_fields = ('created_at', 'updated_at')

    fieldsets = (
        ('Doctor Information', {
            'fields': ('name', 'email', 'phone')
        }),
        ('Professional Details', {
            'fields': ('specialization', 'license_number', 'experience_years')
        }),
        ('Address', {
            'fields': ('address',)
        }),
        ('System Fields', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    ordering = ('-created_at',)
