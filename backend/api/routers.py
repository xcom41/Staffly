from rest_framework.routers import DefaultRouter

from .views import (
    VacancyViewSet,
    ResumeViewSet,
    ApplicationViewSet,
    InterviewViewSet,
    NoteViewSet,
    CommunicationViewSet,
    NotificationViewSet,
)

router = DefaultRouter()

router.register("vacancies", VacancyViewSet, basename="vacancy")
router.register("resumes", ResumeViewSet, basename="resume")
router.register("applications", ApplicationViewSet, basename="application")
router.register("interviews", InterviewViewSet, basename="interview")
router.register("notes", NoteViewSet, basename="note")
router.register("communications", CommunicationViewSet, basename="communication")
router.register("notifications", NotificationViewSet, basename="notification")

urlpatterns = router.urls