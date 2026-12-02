from django.contrib import admin
from .models import Note, Communication, Interview, Notification


@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "author",
        "applicant",
        "employer",
        "created_at"
    )
    list_filter = ("created_at",)
    search_fields = ("text", "author__email")


@admin.register(Communication)
class CommunicationAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "author",
        "communication_type",
        "subject",
        "created_at"
    )
    list_filter = ("communication_type", "created_at")
    search_fields = ("subject", "description", "author__email")


@admin.register(Interview)
class InterviewAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "application",
        "organizer",
        "scheduled_at",
        "status"
    )
    list_filter = ("status", "scheduled_at")
    search_fields = (
        "application__vacancy__title",
        "application__resume__title",
        "organizer__email"
    )


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "user",
        "title",
        "notification_type",
        "is_read",
        "created_at"
    )
    list_filter = ("notification_type", "is_read", "created_at")
    search_fields = ("user__email", "title", "message")