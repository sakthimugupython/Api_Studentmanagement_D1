from django.contrib import admin
from .models import Student

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'email', 'date_of_birth', 'gender', 'is_active')
    list_filter = ('gender', 'is_active', 'admission_date')
    search_fields = ('first_name', 'last_name', 'email')
    date_hierarchy = 'admission_date'
    ordering = ('-admission_date',)
    fieldsets = (
        ('Personal Info', {
            'fields': ('first_name', 'last_name', 'email', 'date_of_birth', 'gender')
        }),
        ('Contact Info', {
            'fields': ('address', 'phone_number'),
            'classes': ('collapse',)
        }),
        ('Status', {
            'fields': ('is_active', 'admission_date')
        }),
    )
    readonly_fields = ('admission_date',)
