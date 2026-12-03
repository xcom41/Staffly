from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from .analytics import AnalyticsView

from .views import (
    ApiStatusView,
    ApplicantRegistrationView,
    EmployerRegistrationView,
    CurrentUserView,
    VacancyViewSet,
    ResumeViewSet,
    ApplicationViewSet,
    InterviewViewSet,
    NoteViewSet,
    CommunicationViewSet,
    NotificationViewSet,
    CityViewSet,
    IndustryViewSet,
    SpecializationViewSet,
    WorkFormatViewSet,
)

router = DefaultRouter()

router.register("vacancies", VacancyViewSet, basename="vacancy")
router.register("resumes", ResumeViewSet, basename="resume")
router.register("applications", ApplicationViewSet, basename="application")
router.register("interviews", InterviewViewSet, basename="interview")
router.register("notes", NoteViewSet, basename="note")
router.register("communications", CommunicationViewSet, basename="communication")
router.register("notifications", NotificationViewSet, basename="notification")
router.register("cities", CityViewSet, basename="city")
router.register("industries", IndustryViewSet, basename="industry")
router.register("specializations", SpecializationViewSet, basename="specialization")
router.register("work-formats", WorkFormatViewSet, basename="work-format")

urlpatterns = [
    path("", include(router.urls)),

    path("status/", ApiStatusView.as_view(), name="api-status"),

    path(
        "register/applicant/",
        ApplicantRegistrationView.as_view(),
        name="register-applicant"
    ),

    path(
        "register/employer/",
        EmployerRegistrationView.as_view(),
        name="register-employer"
    ),

    path(
        "login/",
        TokenObtainPairView.as_view(),
        name="token-obtain-pair"
    ),

    path(
        "token/refresh/",
        TokenRefreshView.as_view(),
        name="token-refresh"
    ),

    path(
        "me/",
        CurrentUserView.as_view(),
        name="current-user"
    ),

    path(
        "analytics/",
        AnalyticsView.as_view(),
        name="analytics"
    ),
]
