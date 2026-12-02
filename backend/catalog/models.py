from django.db import models


class City(models.Model):
    name = models.CharField(
        max_length=100,
        unique=True,
        verbose_name="Название города"
    )

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Город"
        verbose_name_plural = "Города"
        ordering = ["name"]


class Industry(models.Model):
    name = models.CharField(
        max_length=150,
        unique=True,
        verbose_name="Название отрасли"
    )

    description = models.TextField(
        blank=True,
        verbose_name="Описание"
    )

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Отрасль"
        verbose_name_plural = "Отрасли"
        ordering = ["name"]


class Specialization(models.Model):
    industry = models.ForeignKey(
        Industry,
        on_delete=models.PROTECT,
        related_name="specializations",
        verbose_name="Отрасль"
    )

    name = models.CharField(
        max_length=150,
        verbose_name="Название специализации"
    )

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Специализация"
        verbose_name_plural = "Специализации"
        ordering = ["name"]
        constraints = [
            models.UniqueConstraint(
                fields=["industry", "name"],
                name="unique_specialization_per_industry"
            )
        ]


class WorkFormat(models.Model):
    name = models.CharField(
        max_length=100,
        unique=True,
        verbose_name="Формат работы"
    )

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Формат работы"
        verbose_name_plural = "Форматы работы"
        ordering = ["name"]
