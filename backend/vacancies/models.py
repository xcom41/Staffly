from django.db import models
from django.db.models import Q, F

from accounts.models import EmployerProfile
from catalog.models import City, Specialization, WorkFormat


class Vacancy(models.Model):

    class Status(models.TextChoices):
        DRAFT = "draft", "Черновик"
        PUBLISHED = "published", "Опубликована"
        CLOSED = "closed", "Закрыта"

    employer = models.ForeignKey(
        EmployerProfile,
        on_delete=models.CASCADE,
        related_name="vacancies",
        verbose_name="Работодатель"
    )

    title = models.CharField(
        max_length=255,
        verbose_name="Название вакансии"
    )

    description = models.TextField(
        verbose_name="Описание вакансии"
    )

    city = models.ForeignKey(
        City,
        on_delete=models.PROTECT,
        related_name="vacancies",
        verbose_name="Город"
    )

    salary_from = models.PositiveIntegerField(
        null=True,
        blank=True,
        verbose_name="Зарплата от"
    )

    salary_to = models.PositiveIntegerField(
        null=True,
        blank=True,
        verbose_name="Зарплата до"
    )

    experience_years = models.PositiveSmallIntegerField(
        default=0,
        verbose_name="Требуемый опыт (лет)"
    )

    specialization = models.ForeignKey(
        Specialization,
        on_delete=models.PROTECT,
        related_name="vacancies",
        verbose_name="Специализация"
    )

    work_format = models.ForeignKey(
        WorkFormat,
        on_delete=models.PROTECT,
        related_name="vacancies",
        verbose_name="Формат работы"
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.DRAFT,
        verbose_name="Статус"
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
        verbose_name = "Вакансия"
        verbose_name_plural = "Вакансии"
        ordering = ["-created_at"]
        constraints = [
            models.CheckConstraint(
                condition=(
                    Q(salary_from__isnull=True)
                    | Q(salary_to__isnull=True)
                    | Q(salary_from__lte=F("salary_to"))
                ),
                name="vacancy_salary_range_valid"
            )
        ]
        indexes = [
            models.Index(fields=["status", "city"]),
            models.Index(fields=["specialization"]),
            models.Index(fields=["work_format"]),
        ]

    def __str__(self):
        return self.title
