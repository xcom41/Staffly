from django.db.models import Avg, Count, DurationField, ExpressionWrapper, F

from rest_framework.exceptions import PermissionDenied
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from applications.models import Application, ApplicationStageHistory
from vacancies.models import Vacancy


class AnalyticsView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        # Аналитика доступна только сотрудникам агентства
        if request.user.role != "agency":
            raise PermissionDenied(
                "Статистика доступна только сотрудникам агентства."
            )

        # Количество вакансий по статусам
        vacancy_counts = dict(
            Vacancy.objects
            .values("status")
            .annotate(total=Count("id"))
            .values_list("status", "total")
        )

        vacancy_stats = {
            status: vacancy_counts.get(status, 0)
            for status, label in Vacancy.Status.choices
        }

        # Количество откликов по статусам
        application_counts = dict(
            Application.objects
            .values("status")
            .annotate(total=Count("id"))
            .values_list("status", "total")
        )

        application_stats = {
            status: application_counts.get(status, 0)
            for status, label in Application.Status.choices
        }

        # Среднее время от создания отклика до найма кандидата
        average_duration = (
            ApplicationStageHistory.objects
            .filter(new_status=Application.Status.HIRED)
            .aggregate(
                average=Avg(
                    ExpressionWrapper(
                        F("created_at") - F("application__created_at"),
                        output_field=DurationField()
                    )
                )
            )["average"]
        )

        average_days = (
            round(average_duration.total_seconds() / 86400, 2)
            if average_duration is not None
            else None
        )

        return Response({
            "vacancies": {
                "total": sum(vacancy_stats.values()),
                "by_status": vacancy_stats,
            },
            "applications": {
                "total": sum(application_stats.values()),
                "by_status": application_stats,
            },
            "average_time_to_hire_days": average_days,
        })
