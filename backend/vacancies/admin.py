
from django.contrib import admin
from .models import Vacancy


@admin.register(Vacancy)
class VacancyAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "employer",
        "city",
        "salary_from",
        "salary_to",
        "status",
        "created_at",
    )

    list_filter = ("status", "city", "work_format")
    search_fields = ("title", "description")
