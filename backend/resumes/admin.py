from django.contrib import admin
from .models import Resume


@admin.register(Resume)
class ResumeAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "applicant",
        "city",
        "expected_salary",
        "experience_years",
        "is_active",
    )

    list_filter = ("city", "work_format", "is_active")
    search_fields = ("title", "description")
