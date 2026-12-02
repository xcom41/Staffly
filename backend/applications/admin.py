from django.contrib import admin

from .models import Application, ApplicationStageHistory


class ApplicationStageHistoryInline(admin.TabularInline):
    model = ApplicationStageHistory
    extra = 0
    readonly_fields = (
        "old_status",
        "new_status",
        "changed_by",
        "comment",
        "created_at",
    )
    can_delete = False


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "vacancy",
        "resume",
        "status",
        "created_at",
    )

    list_filter = ("status", "created_at")
    search_fields = ("vacancy__title", "resume__title")

    inlines = [ApplicationStageHistoryInline]

    def save_model(self, request, obj, form, change):
        old_status = None

        if change:
            old_status = (
                Application.objects
                .filter(pk=obj.pk)
                .values_list("status", flat=True)
                .first()
            )

        super().save_model(request, obj, form, change)

        if old_status != obj.status:
            ApplicationStageHistory.objects.create(
                application=obj,
                old_status=old_status or "",
                new_status=obj.status,
                changed_by=request.user,
            )


@admin.register(ApplicationStageHistory)
class ApplicationStageHistoryAdmin(admin.ModelAdmin):
    list_display = (
        "application",
        "old_status",
        "new_status",
        "changed_by",
        "created_at",
    )

    list_filter = ("new_status", "created_at")
    readonly_fields = (
        "application",
        "old_status",
        "new_status",
        "changed_by",
        "comment",
        "created_at",
    )
