from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken

from rest_framework import viewsets
from rest_framework.exceptions import PermissionDenied

from vacancies.models import Vacancy
from .serializers import VacancySerializer
from .permissions import IsEmployerOrReadOnly

from resumes.models import Resume
from .serializers import ResumeSerializer
from .permissions import ResumePermission

from django.db import transaction
from rest_framework.exceptions import PermissionDenied

from applications.models import Application, ApplicationStageHistory
from recruitment.models import Notification

from catalog.models import City, Industry, Specialization, WorkFormat

from .serializers import ApplicationSerializer
from .permissions import ApplicationPermission

from django.db import models

from rest_framework.decorators import action

from .serializers import (
    ApplicantRegistrationSerializer,
    EmployerRegistrationSerializer,
    UserSerializer,
)

from recruitment.models import (
    Interview,
    Note,
    Communication,
    Notification,
)

from .serializers import (
    InterviewSerializer,
    NoteSerializer,
    CommunicationSerializer,
    NotificationSerializer,
)

from .permissions import (
    InterviewPermission,
    AgencyOnlyPermission,
    NotificationPermission,
)

from .serializers import (
    CitySerializer,
    IndustrySerializer,
    SpecializationSerializer,
    WorkFormatSerializer,
)

class VacancyViewSet(viewsets.ModelViewSet):
    serializer_class = VacancySerializer
    permission_classes = [IsEmployerOrReadOnly]

    def get_queryset(self):
        user = self.request.user

        queryset = Vacancy.objects.select_related(
            "employer",
            "city",
            "specialization",
            "work_format"
        )

        if user.is_authenticated:
            if user.role == "agency":
                pass
            elif user.role == "employer":
                queryset = queryset.filter(employer__user=user)
            else:
                queryset = queryset.filter(
                    status=Vacancy.Status.PUBLISHED
                )
        else:
            queryset = queryset.filter(
                status=Vacancy.Status.PUBLISHED
            )

        params = self.request.query_params

        city = params.get("city")
        specialization = params.get("specialization")
        work_format = params.get("work_format")
        experience = params.get("experience")
        salary_from = params.get("salary_from")
        salary_to = params.get("salary_to")
        search = params.get("search")

        if city:
            queryset = queryset.filter(city_id=city)

        if specialization:
            queryset = queryset.filter(
                specialization_id=specialization
            )

        if work_format:
            queryset = queryset.filter(work_format_id=work_format)

        if experience:
            queryset = queryset.filter(
                experience_years__lte=experience
            )

        if salary_from:
            queryset = queryset.filter(
                salary_to__gte=salary_from
            )

        if salary_to:
            queryset = queryset.filter(
                salary_from__lte=salary_to
            )

        if search:
            queryset = queryset.filter(
                models.Q(title__icontains=search)
                | models.Q(description__icontains=search)
            )

        return queryset

    def perform_create(self, serializer):
        user = self.request.user

        try:
            employer_profile = user.employer_profile
        except AttributeError:
            raise PermissionDenied(
                "У пользователя отсутствует профиль работодателя."
            )

        serializer.save(employer=employer_profile)

    @action(detail=True, methods=["get"], url_path="matches")
    def matches(self, request, pk=None):
        user = request.user

        if not user.is_authenticated or user.role not in ["employer", "agency"]:
            raise PermissionDenied(
                "Подбор кандидатов доступен работодателям и сотрудникам агентства."
            )

        vacancy = self.get_object()

        resumes = Resume.objects.filter(
            is_active=True
        ).select_related(
            "applicant",
            "applicant__user",
            "city",
            "specialization",
            "work_format"
        )

        results = []

        for resume in resumes:
            score = 0
            reasons = []

            # Совпадение специализации
            if resume.specialization_id == vacancy.specialization_id:
                score += 35
                reasons.append("Совпадает специализация")

            # Совпадение города
            if resume.city_id == vacancy.city_id:
                score += 20
                reasons.append("Совпадает город")

            # Совпадение формата работы
            if resume.work_format_id == vacancy.work_format_id:
                score += 20
                reasons.append("Совпадает формат работы")

            # Достаточный опыт
            if resume.experience_years >= vacancy.experience_years:
                score += 15
                reasons.append("Достаточный опыт работы")

            # Совпадение зарплатных ожиданий
            if (
                    resume.expected_salary is not None
                    and vacancy.salary_to is not None
                    and resume.expected_salary <= vacancy.salary_to
            ):
                score += 10
                reasons.append("Зарплатные ожидания подходят")

            results.append({
                "resume": ResumeSerializer(resume).data,
                "match_score": score,
                "match_reasons": reasons,
            })

        results.sort(
            key=lambda item: item["match_score"],
            reverse=True
        )

        return Response({
            "vacancy": vacancy.title,
            "total_candidates": len(results),
            "matches": results,
        })


class ApiStatusView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        return Response({
            "status": "success",
            "message": "Staffly API работает!",
            "version": "1.0"
        })


class ApplicantRegistrationView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = ApplicantRegistrationSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()

        refresh = RefreshToken.for_user(user)

        return Response({
            "message": "Регистрация соискателя прошла успешно",
            "user": UserSerializer(user).data,
            "refresh": str(refresh),
            "access": str(refresh.access_token),
        }, status=status.HTTP_201_CREATED)


class EmployerRegistrationView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = EmployerRegistrationSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()

        refresh = RefreshToken.for_user(user)

        return Response({
            "message": "Регистрация работодателя прошла успешно",
            "user": UserSerializer(user).data,
            "refresh": str(refresh),
            "access": str(refresh.access_token),
        }, status=status.HTTP_201_CREATED)


class CurrentUserView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response(UserSerializer(request.user).data)

class ResumeViewSet(viewsets.ModelViewSet):
    serializer_class = ResumeSerializer
    permission_classes = [ResumePermission]

    def get_queryset(self):
        user = self.request.user

        queryset = Resume.objects.select_related(
            "applicant",
            "applicant__user",
            "city",
            "specialization",
            "work_format"
        )

        if not user or not user.is_authenticated:
            queryset = queryset.filter(is_active=True)

        elif user.role == "agency":
            pass

        elif user.role == "applicant":
            queryset = queryset.filter(applicant__user=user)

        elif user.role == "employer":
            queryset = queryset.filter(is_active=True)

        else:
            return Resume.objects.none()

        params = self.request.query_params

        city = params.get("city")
        specialization = params.get("specialization")
        work_format = params.get("work_format")
        experience = params.get("experience")
        salary_from = params.get("salary_from")
        salary_to = params.get("salary_to")
        search = params.get("search")

        if city:
            queryset = queryset.filter(city_id=city)

        if specialization:
            queryset = queryset.filter(
                specialization_id=specialization
            )

        if work_format:
            queryset = queryset.filter(work_format_id=work_format)

        if experience:
            queryset = queryset.filter(
                experience_years__gte=experience
            )

        if salary_from:
            queryset = queryset.filter(
                expected_salary__gte=salary_from
            )

        if salary_to:
            queryset = queryset.filter(
                expected_salary__lte=salary_to
            )

        if search:
            queryset = queryset.filter(
                models.Q(title__icontains=search)
                | models.Q(description__icontains=search)
            )

        return queryset

    def perform_create(self, serializer):
        user = self.request.user

        try:
            profile = user.applicant_profile
        except AttributeError:
            raise PermissionDenied(
                "У пользователя отсутствует профиль соискателя."
            )

        serializer.save(applicant=profile)

class ApplicationViewSet(viewsets.ModelViewSet):
    serializer_class = ApplicationSerializer
    permission_classes = [ApplicationPermission]

    def get_queryset(self):
        user = self.request.user

        queryset = Application.objects.select_related(
            "vacancy",
            "vacancy__employer",
            "vacancy__employer__user",
            "resume",
            "resume__applicant",
            "resume__applicant__user",
        )

        if user.role == "agency":
            return queryset.all()

        if user.role == "applicant":
            return queryset.filter(
                resume__applicant__user=user
            )

        if user.role == "employer":
            return queryset.filter(
                vacancy__employer__user=user
            )

        return Application.objects.none()

    @transaction.atomic
    def perform_create(self, serializer):
        user = self.request.user

        resume = serializer.validated_data["resume"]
        vacancy = serializer.validated_data["vacancy"]

        if resume.applicant.user_id != user.id:
            raise PermissionDenied(
                "Нельзя отправить отклик с чужого резюме."
            )

        if vacancy.status != Vacancy.Status.PUBLISHED:
            raise PermissionDenied(
                "Нельзя откликнуться на неопубликованную вакансию."
            )

        application = serializer.save(
            status=Application.Status.NEW
        )

        ApplicationStageHistory.objects.create(
            application=application,
            old_status="",
            new_status=Application.Status.NEW,
            changed_by=user,
            comment="Отклик создан."
        )

        Notification.objects.create(
            user=vacancy.employer.user,
            notification_type=Notification.NotificationType.APPLICATION,
            title="Новый отклик",
            message=f"На вакансию «{vacancy.title}» поступил новый отклик."
        )

    @transaction.atomic
    def perform_update(self, serializer):
        application = self.get_object()
        old_status = application.status

        updated_application = serializer.save()
        new_status = updated_application.status

        if old_status != new_status:
            ApplicationStageHistory.objects.create(
                application=updated_application,
                old_status=old_status,
                new_status=new_status,
                changed_by=self.request.user,
                comment="Статус изменён через API."
            )

            Notification.objects.create(
                user=updated_application.resume.applicant.user,
                notification_type=Notification.NotificationType.STATUS,
                title="Изменение статуса отклика",
                message=(
                    f"Статус вашего отклика на вакансию "
                    f"«{updated_application.vacancy.title}» изменён."
                )
            )

class InterviewViewSet(viewsets.ModelViewSet):
    serializer_class = InterviewSerializer
    permission_classes = [InterviewPermission]

    def get_queryset(self):
        user = self.request.user

        queryset = Interview.objects.select_related(
            "application",
            "application__vacancy",
            "application__vacancy__employer",
            "application__resume",
            "application__resume__applicant",
            "organizer",
        )

        if user.role == "agency":
            return queryset.all()

        if user.role == "employer":
            return queryset.filter(
                application__vacancy__employer__user=user
            )

        if user.role == "applicant":
            return queryset.filter(
                application__resume__applicant__user=user
            )

        return Interview.objects.none()

    def perform_create(self, serializer):
        user = self.request.user
        application = serializer.validated_data["application"]

        if (
            user.role == "employer"
            and application.vacancy.employer.user_id != user.id
        ):
            raise PermissionDenied(
                "Нельзя назначить собеседование по чужой вакансии."
            )

        serializer.save(organizer=user)


class NoteViewSet(viewsets.ModelViewSet):
    serializer_class = NoteSerializer
    permission_classes = [AgencyOnlyPermission]

    def get_queryset(self):
        return Note.objects.select_related(
            "author",
            "applicant",
            "employer",
            "vacancy",
            "resume",
            "application",
        ).all()

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


class CommunicationViewSet(viewsets.ModelViewSet):
    serializer_class = CommunicationSerializer
    permission_classes = [AgencyOnlyPermission]

    def get_queryset(self):
        return Communication.objects.select_related(
            "author",
            "applicant",
            "employer",
        ).all()

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


class NotificationViewSet(viewsets.ModelViewSet):
    serializer_class = NotificationSerializer
    permission_classes = [NotificationPermission]

    http_method_names = ["get", "patch", "head", "options"]

    def get_queryset(self):
        return Notification.objects.filter(
            user=self.request.user
        )

    def perform_update(self, serializer):
        serializer.save()


class CityViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = City.objects.all()
    serializer_class = CitySerializer
    permission_classes = [AllowAny]


class IndustryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Industry.objects.all()
    serializer_class = IndustrySerializer
    permission_classes = [AllowAny]


class SpecializationViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = SpecializationSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        queryset = Specialization.objects.select_related("industry")

        industry_id = self.request.query_params.get("industry")

        if industry_id:
            queryset = queryset.filter(industry_id=industry_id)

        return queryset


class WorkFormatViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = WorkFormat.objects.all()
    serializer_class = WorkFormatSerializer
    permission_classes = [AllowAny]
