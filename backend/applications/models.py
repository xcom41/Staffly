from django.db import models
from django.conf import settings

from resumes.models import Resume
from vacancies.models import Vacancy


class Application(models.Model):

    class Status(models.TextChoices):
        NEW = "new", "Новый"
        REVIEWING = "reviewing", "На рассмотрении"
        INTERVIEW = "interview", "Собеседование"
        OFFER = "offer", "Оффер"
        HIRED = "hired", "Нанят"
        REJECTED = "rejected", "Отклонён"

    vacancy = models.ForeignKey(
        Vacancy,
        on_delete=models.CASCADE,
        related_name="applications",
        verbose_name="Вакансия"
    )

    resume = models.ForeignKey(
        Resume,
        on_delete=models.CASCADE,
        related_name="applications",
        verbose_name="Резюме"
    )

    message = models.TextField(
        blank=True,
        verbose_name="Сопроводительное письмо"
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.NEW,
        verbose_name="Статус отклика"
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Дата отклика"
    )

    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="Дата обновления"
    )

    class Meta:
        verbose_name = "Отклик"
        verbose_name_plural = "Отклики"
        ordering = ["-created_at"]
        constraints = [
            models.UniqueConstraint(
                fields=["vacancy", "resume"],
                name="unique_application_per_vacancy_resume"
            )
        ]
        indexes = [
            models.Index(fields=["status", "created_at"]),
            models.Index(fields=["vacancy", "status"]),
        ]

    def __str__(self):
        return f"{self.resume} — {self.vacancy}"


class ApplicationStageHistory(models.Model):

    application = models.ForeignKey(
        Application,
        on_delete=models.CASCADE,
        related_name="stage_history",
        verbose_name="Отклик"
    )

    old_status = models.CharField(
        max_length=20,
        blank=True,
        verbose_name="Предыдущий статус"
    )

    new_status = models.CharField(
        max_length=20,
        choices=Application.Status.choices,
        verbose_name="Новый статус"
    )

    changed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="application_status_changes",
        verbose_name="Кто изменил"
    )

    comment = models.TextField(
        blank=True,
        verbose_name="Комментарий"
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Дата изменения"
    )

    class Meta:
        verbose_name = "История этапов отклика"
        verbose_name_plural = "История этапов откликов"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.application}: {self.old_status} → {self.new_status}"
