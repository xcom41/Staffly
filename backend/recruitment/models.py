from django.db import models
from django.conf import settings

from accounts.models import ApplicantProfile, EmployerProfile
from vacancies.models import Vacancy
from resumes.models import Resume
from applications.models import Application


class Note(models.Model):
    """
    Внутренняя заметка сотрудника кадрового агентства.
    """

    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="recruitment_notes",
        verbose_name="Автор заметки"
    )

    applicant = models.ForeignKey(
        ApplicantProfile,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="notes",
        verbose_name="Соискатель"
    )

    employer = models.ForeignKey(
        EmployerProfile,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="notes",
        verbose_name="Работодатель"
    )

    vacancy = models.ForeignKey(
        Vacancy,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="notes",
        verbose_name="Вакансия"
    )

    resume = models.ForeignKey(
        Resume,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="notes",
        verbose_name="Резюме"
    )

    application = models.ForeignKey(
        Application,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="notes",
        verbose_name="Отклик"
    )

    text = models.TextField(verbose_name="Текст заметки")

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Дата создания"
    )

    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="Дата обновления"
    )

    class Meta:
        verbose_name = "Заметка"
        verbose_name_plural = "Заметки"
        ordering = ["-created_at"]

    def __str__(self):
        return f"Заметка от {self.author}"


class Communication(models.Model):
    """
    История взаимодействия сотрудника агентства с клиентами.
    """

    class CommunicationType(models.TextChoices):
        PHONE = "phone", "Телефонный звонок"
        EMAIL = "email", "Электронная почта"
        MEETING = "meeting", "Личная встреча"
        ONLINE = "online", "Онлайн-встреча"

    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="communications",
        verbose_name="Сотрудник агентства"
    )

    applicant = models.ForeignKey(
        ApplicantProfile,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="communications",
        verbose_name="Соискатель"
    )

    employer = models.ForeignKey(
        EmployerProfile,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="communications",
        verbose_name="Работодатель"
    )

    communication_type = models.CharField(
        max_length=20,
        choices=CommunicationType.choices,
        verbose_name="Тип общения"
    )

    subject = models.CharField(
        max_length=255,
        verbose_name="Тема общения"
    )

    description = models.TextField(
        blank=True,
        verbose_name="Описание общения"
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Дата общения"
    )

    class Meta:
        verbose_name = "История общения"
        verbose_name_plural = "История общения"
        ordering = ["-created_at"]

    def __str__(self):
        return self.subject

class Interview(models.Model):
    """
    Собеседование с кандидатом по конкретному отклику.
    """

    class Status(models.TextChoices):
        SCHEDULED = "scheduled", "Запланировано"
        COMPLETED = "completed", "Проведено"
        CANCELLED = "cancelled", "Отменено"

    application = models.ForeignKey(
        Application,
        on_delete=models.CASCADE,
        related_name="interviews",
        verbose_name="Отклик"
    )

    organizer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="organized_interviews",
        verbose_name="Организатор"
    )

    scheduled_at = models.DateTimeField(
        verbose_name="Дата и время собеседования"
    )

    location = models.CharField(
        max_length=255,
        blank=True,
        verbose_name="Место проведения"
    )

    meeting_url = models.URLField(
        blank=True,
        verbose_name="Ссылка на онлайн-встречу"
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.SCHEDULED,
        verbose_name="Статус"
    )

    result = models.TextField(
        blank=True,
        verbose_name="Результат собеседования"
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Дата создания"
    )

    class Meta:
        verbose_name = "Собеседование"
        verbose_name_plural = "Собеседования"
        ordering = ["scheduled_at"]

    def __str__(self):
        return f"Собеседование: {self.application}"

class Notification(models.Model):
    """
    Уведомление пользователя системы.
    """

    class NotificationType(models.TextChoices):
        APPLICATION = "application", "Отклик"
        INTERVIEW = "interview", "Собеседование"
        STATUS = "status", "Изменение статуса"
        GENERAL = "general", "Общее уведомление"

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="notifications",
        verbose_name="Получатель"
    )

    notification_type = models.CharField(
        max_length=20,
        choices=NotificationType.choices,
        default=NotificationType.GENERAL,
        verbose_name="Тип уведомления"
    )

    title = models.CharField(
        max_length=255,
        verbose_name="Заголовок"
    )

    message = models.TextField(
        verbose_name="Текст уведомления"
    )

    is_read = models.BooleanField(
        default=False,
        verbose_name="Прочитано"
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Дата создания"
    )

    class Meta:
        verbose_name = "Уведомление"
        verbose_name_plural = "Уведомления"
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["user", "is_read", "created_at"]),
        ]

    def __str__(self):
        return f"{self.title} — {self.user.email}"