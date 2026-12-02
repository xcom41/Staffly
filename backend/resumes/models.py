from django.db import models

from accounts.models import ApplicantProfile
from catalog.models import City, Specialization, WorkFormat


class Resume(models.Model):

    applicant = models.ForeignKey(
        ApplicantProfile,
        on_delete=models.CASCADE,
        related_name="resumes",
        verbose_name="Соискатель"
    )

    title = models.CharField(
        max_length=255,
        verbose_name="Название резюме"
    )

    description = models.TextField(
        verbose_name="О себе и опыт работы"
    )

    city = models.ForeignKey(
        City,
        on_delete=models.PROTECT,
        related_name="resumes",
        verbose_name="Город"
    )

    expected_salary = models.PositiveIntegerField(
        null=True,
        blank=True,
        verbose_name="Ожидаемая зарплата"
    )

    experience_years = models.PositiveSmallIntegerField(
        default=0,
        verbose_name="Опыт работы (лет)"
    )

    specialization = models.ForeignKey(
        Specialization,
        on_delete=models.PROTECT,
        related_name="resumes",
        verbose_name="Специализация"
    )

    work_format = models.ForeignKey(
        WorkFormat,
        on_delete=models.PROTECT,
        related_name="resumes",
        verbose_name="Формат работы"
    )

    is_active = models.BooleanField(
        default=True,
        verbose_name="Активно"
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Дата создания"
    )

    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="Дата обновления"
    )

    class Meta:
        verbose_name = "Резюме"
        verbose_name_plural = "Резюме"
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["city", "specialization"]),
            models.Index(fields=["work_format"]),
            models.Index(fields=["is_active"]),
        ]

    def __str__(self):
        return self.title
