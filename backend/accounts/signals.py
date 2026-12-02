from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import User, ApplicantProfile, EmployerProfile


@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if instance.role == User.Role.APPLICANT:
        ApplicantProfile.objects.get_or_create(user=instance)

    elif instance.role == User.Role.EMPLOYER:
        EmployerProfile.objects.get_or_create(user=instance)
