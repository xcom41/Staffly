from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .analytics import AnalyticsView

from .views import (
    ApiStatusView,
    ApplicantRegistrationView,
    EmployerRegistrationView,
    CurrentUserView,
)

urlpatterns = [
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