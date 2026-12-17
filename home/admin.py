from django.contrib import admin
from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = (
        'roll_no',
        'registration_number',
        'name',
        'email',
        'mobile_number',
    )

    search_fields = (
        'name',
        'email',
        'registration_number',
    )