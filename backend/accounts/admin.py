from django.contrib import admin
from .models import User, ApplicantProfile, EmployerProfile


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ("email", "username", "role", "is_staff")
    list_filter = ("role", "is_staff")
    search_fields = ("email", "username")


@admin.register(ApplicantProfile)
class ApplicantProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "first_name", "last_name", "city")
    search_fields = ("user__email", "first_name", "last_name")


@admin.register(EmployerProfile)
class EmployerProfileAdmin(admin.ModelAdmin):
    list_display = ("company_name", "user", "city")
    search_fields = ("company_name", "user__email")
