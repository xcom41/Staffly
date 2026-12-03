from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsEmployerOrReadOnly(BasePermission):
    """
    Просмотр доступен всем.
    Изменение вакансий доступно только работодателям.
    """

    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True

        return (
            request.user
            and request.user.is_authenticated
            and request.user.role == "employer"
        )


class ResumePermission(BasePermission):
    """
    Гости и работодатели могут просматривать резюме.
    Соискатель управляет своими резюме.
    Сотрудник агентства имеет полный доступ.
    """

    def has_permission(self, request, view):
        user = request.user

        # Публичный просмотр для всех
        if request.method in SAFE_METHODS:
            if not user or not user.is_authenticated:
                return True

            return user.role in ["applicant", "employer", "agency"]

        # Изменять резюме могут только авторизованные пользователи
        if not user or not user.is_authenticated:
            return False

        return user.role in ["applicant", "agency"]

    def has_object_permission(self, request, view, obj):
        user = request.user

        # Гости могут только просматривать
        if not user or not user.is_authenticated:
            return request.method in SAFE_METHODS

        if user.role == "agency":
            return True

        if user.role == "applicant":
            return obj.applicant.user_id == user.id

        if user.role == "employer":
            return request.method in SAFE_METHODS

        return False

class ApplicationPermission(BasePermission):
    """
    Соискатель создаёт отклики и просматривает свои.
    Работодатель просматривает отклики на свои вакансии
    и меняет их статусы.
    Сотрудник агентства имеет полный доступ.
    """

    def has_permission(self, request, view):
        user = request.user

        if not user or not user.is_authenticated:
            return False

        if user.role == "agency":
            return True

        if request.method in SAFE_METHODS:
            return user.role in ["applicant", "employer"]

        if request.method == "POST":
            return user.role == "applicant"

        if request.method in ["PUT", "PATCH"]:
            return user.role == "employer"

        return False

    def has_object_permission(self, request, view, obj):
        user = request.user

        if user.role == "agency":
            return True

        if user.role == "applicant":
            return obj.resume.applicant.user_id == user.id

        if user.role == "employer":
            return obj.vacancy.employer.user_id == user.id

        return False

class InterviewPermission(BasePermission):
    """
    Агентство и работодатель могут управлять собеседованиями.
    Соискатель может только просматривать свои собеседования.
    """

    def has_permission(self, request, view):
        user = request.user

        if not user or not user.is_authenticated:
            return False

        if user.role == "agency":
            return True

        if user.role == "employer":
            return True

        return (
            user.role == "applicant"
            and request.method in SAFE_METHODS
        )

    def has_object_permission(self, request, view, obj):
        user = request.user

        if user.role == "agency":
            return True

        if user.role == "applicant":
            return obj.application.resume.applicant.user_id == user.id

        if user.role == "employer":
            return obj.application.vacancy.employer.user_id == user.id

        return False


class AgencyOnlyPermission(BasePermission):
    """
    Внутренние заметки и история общения доступны
    только сотрудникам кадрового агентства.
    """

    def has_permission(self, request, view):
        return (
            request.user
            and request.user.is_authenticated
            and request.user.role == "agency"
        )


class NotificationPermission(BasePermission):
    """
    Пользователь работает только со своими уведомлениями.
    """

    def has_permission(self, request, view):
        return (
            request.user
            and request.user.is_authenticated
        )

    def has_object_permission(self, request, view, obj):
        return obj.user_id == request.user.id