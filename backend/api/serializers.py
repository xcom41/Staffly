from django.contrib.auth import get_user_model
from rest_framework import serializers

from accounts.models import ApplicantProfile, EmployerProfile
from vacancies.models import Vacancy
from resumes.models import Resume
from applications.models import Application
from catalog.models import City, Industry, Specialization, WorkFormat

import uuid

from recruitment.models import (
    Interview,
    Note,
    Communication,
    Notification,
)

User = get_user_model()


class ApplicantRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)
    first_name = serializers.CharField(max_length=150)

    class Meta:
        model = User
        fields = (
            "email",
            "first_name",
            "password",
        )

    def create(self, validated_data):
        first_name = validated_data["first_name"]

        user = User.objects.create_user(
            email=validated_data["email"],
            username=f"user_{uuid.uuid4().hex}",
            first_name=first_name,
            password=validated_data["password"],
            role=User.Role.APPLICANT,
        )

        ApplicantProfile.objects.update_or_create(
            user=user,
            defaults={
                "first_name": first_name,
            },
        )

        return user


class EmployerRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)
    first_name = serializers.CharField(max_length=150)

    class Meta:
        model = User
        fields = (
            "email",
            "first_name",
            "password",
        )

    def create(self, validated_data):
        first_name = validated_data["first_name"]

        user = User.objects.create_user(
            email=validated_data["email"],
            username=f"user_{uuid.uuid4().hex}",
            first_name=first_name,
            password=validated_data["password"],
            role=User.Role.EMPLOYER,
        )

        EmployerProfile.objects.update_or_create(
            user=user,
            defaults={
                "company_name": "",
            },
        )

        return user


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = (
            "id",
            "email",
            "username",
            "first_name",
            "role",
        )
        read_only_fields = fields

class VacancySerializer(serializers.ModelSerializer):
    employer_name = serializers.CharField(
        source="employer.company_name",
        read_only=True
    )

    class Meta:
        model = Vacancy
        fields = (
            "id",
            "employer",
            "employer_name",
            "title",
            "description",
            "city",
            "salary_from",
            "salary_to",
            "experience_years",
            "specialization",
            "work_format",
            "status",
            "created_at",
            "updated_at",
        )

        read_only_fields = (
            "id",
            "employer",
            "employer_name",
            "created_at",
            "updated_at",
        )

class ResumeSerializer(serializers.ModelSerializer):
    applicant_name = serializers.SerializerMethodField()
    city_name = serializers.CharField(source="city.name", read_only=True)
    specialization_name = serializers.CharField(
        source="specialization.name",
        read_only=True
    )
    work_format_name = serializers.CharField(
        source="work_format.name",
        read_only=True
    )

    class Meta:
        model = Resume
        fields = (
            "id",
            "applicant",
            "applicant_name",
            "title",
            "description",
            "city",
            "city_name",
            "expected_salary",
            "experience_years",
            "specialization",
            "specialization_name",
            "work_format",
            "work_format_name",
            "is_active",
            "created_at",
            "updated_at",
        )

        read_only_fields = (
            "id",
            "applicant",
            "applicant_name",
            "city_name",
            "specialization_name",
            "work_format_name",
            "created_at",
            "updated_at",
        )

    def get_applicant_name(self, obj):
        profile = obj.applicant
        return f"{profile.first_name} {profile.last_name}".strip()

class ApplicationSerializer(serializers.ModelSerializer):
    applicant_name = serializers.SerializerMethodField()
    vacancy_title = serializers.CharField(
        source="vacancy.title",
        read_only=True
    )

    class Meta:
        model = Application
        fields = (
            "id",
            "vacancy",
            "vacancy_title",
            "resume",
            "applicant_name",
            "message",
            "status",
            "created_at",
            "updated_at",
        )

        read_only_fields = (
            "id",
            "applicant_name",
            "created_at",
            "updated_at",
        )

    def get_applicant_name(self, obj):
        profile = obj.resume.applicant
        return f"{profile.first_name} {profile.last_name}".strip()

    def validate(self, attrs):
        request = self.context.get("request")

        if request and request.method == "POST":
            vacancy = attrs.get("vacancy")
            resume = attrs.get("resume")

            if vacancy and vacancy.status != Vacancy.Status.PUBLISHED:
                raise serializers.ValidationError(
                    "Нельзя откликнуться на неопубликованную вакансию."
                )

            if resume and resume.applicant.user_id != request.user.id:
                raise serializers.ValidationError(
                    "Можно откликаться только со своего резюме."
                )

        if request and request.user.role == "employer" and self.instance:
            allowed_fields = {"status"}

            if set(attrs.keys()) - allowed_fields:
                raise serializers.ValidationError(
                    "Работодатель может изменять только статус отклика."
                )

        return attrs

class InterviewSerializer(serializers.ModelSerializer):
    vacancy_title = serializers.CharField(
        source="application.vacancy.title",
        read_only=True
    )

    applicant_name = serializers.SerializerMethodField()

    class Meta:
        model = Interview
        fields = (
            "id",
            "application",
            "vacancy_title",
            "applicant_name",
            "organizer",
            "scheduled_at",
            "location",
            "meeting_url",
            "status",
            "result",
            "created_at",
        )
        read_only_fields = ("id", "organizer", "created_at")

    def get_applicant_name(self, obj):
        profile = obj.application.resume.applicant
        return f"{profile.first_name} {profile.last_name}".strip()


class NoteSerializer(serializers.ModelSerializer):
    author_email = serializers.EmailField(
        source="author.email",
        read_only=True
    )

    class Meta:
        model = Note
        fields = (
            "id",
            "author",
            "author_email",
            "applicant",
            "employer",
            "vacancy",
            "resume",
            "application",
            "text",
            "created_at",
            "updated_at",
        )
        read_only_fields = (
            "id",
            "author",
            "author_email",
            "created_at",
            "updated_at",
        )


class CommunicationSerializer(serializers.ModelSerializer):
    author_email = serializers.EmailField(
        source="author.email",
        read_only=True
    )

    class Meta:
        model = Communication
        fields = (
            "id",
            "author",
            "author_email",
            "applicant",
            "employer",
            "communication_type",
            "subject",
            "description",
            "created_at",
        )
        read_only_fields = (
            "id",
            "author",
            "author_email",
            "created_at",
        )


class NotificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Notification
        fields = (
            "id",
            "notification_type",
            "title",
            "message",
            "is_read",
            "created_at",
        )
        read_only_fields = (
            "id",
            "notification_type",
            "title",
            "message",
            "created_at",
        )


class CitySerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ("id", "name")


class IndustrySerializer(serializers.ModelSerializer):
    class Meta:
        model = Industry
        fields = ("id", "name", "description")


class SpecializationSerializer(serializers.ModelSerializer):
    industry_name = serializers.CharField(
        source="industry.name",
        read_only=True
    )

    class Meta:
        model = Specialization
        fields = ("id", "name", "industry", "industry_name")


class WorkFormatSerializer(serializers.ModelSerializer):
    class Meta:
        model = WorkFormat
        fields = ("id", "name")
