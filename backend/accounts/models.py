from django.contrib.auth.models import AbstractUser
from django.db import models
from django.conf import settings


class User(AbstractUser):
    class Role(models.TextChoices):
        APPLICANT = "applicant", "Соискатель"
        EMPLOYER = "employer", "Работодатель"
        AGENCY = "agency", "Сотрудник агентства"

    email = models.EmailField(
        unique=True,
        verbose_name="Электронная почта"
    )

    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.APPLICANT,
        verbose_name="Роль пользователя"
    )

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["username"]

    class Meta:
        verbose_name = "Пользователь"
        verbose_name_plural = "Пользователи"

    def __str__(self):
        return self.email

class ApplicantProfile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="applicant_profile",
        verbose_name="Пользователь"
    )

    first_name = models.CharField(
        max_length=100,
        verbose_name="Имя",
        blank=True
    )

    last_name = models.CharField(
        max_length=100,
        verbose_name="Фамилия",
        blank=True
    )

    phone = models.CharField(
        max_length=20,
        blank=True,
        verbose_name="Телефон"
    )

    city = models.CharField(
        max_length=100,
        blank=True,
        verbose_name="Город"
    )

    photo = models.ImageField(
        upload_to="applicants/",
        blank=True,
        null=True,
        verbose_name="Фотография"
    )

    def __str__(self):
        return f"Профиль соискателя: {self.user.email}"

    class Meta:
        verbose_name = "Профиль соискателя"
        verbose_name_plural = "Профили соискателей"


class EmployerProfile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="employer_profile",
        verbose_name="Пользователь"
    )

    company_name = models.CharField(
        max_length=255,
        verbose_name="Название компании"
    )

    description = models.TextField(
        blank=True,
        verbose_name="Описание компании"
    )

    website = models.URLField(
        blank=True,
        verbose_name="Сайт компании"
    )

    city = models.CharField(
        max_length=100,
        blank=True,
        verbose_name="Город"
    )

    phone = models.CharField(
        max_length=20,
        blank=True,
        verbose_name="Контактный телефон"
    )

    def __str__(self):
        return self.company_name

    class Meta:
        verbose_name = "Профиль работодателя"
        verbose_name_plural = "Профили работодателей"
