from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status

from accounts.models import User, EmployerProfile, ApplicantProfile
from catalog.models import City, Industry, Specialization, WorkFormat
from vacancies.models import Vacancy
from resumes.models import Resume


class StafflyAPITests(APITestCase):

    def setUp(self):
        # Создаём справочники
        self.city = City.objects.create(name="Киров")
        self.industry = Industry.objects.create(name="IT")
        self.specialization = Specialization.objects.create(
            name="Python-разработчик",
            industry=self.industry
        )
        self.work_format = WorkFormat.objects.create(name="Удалённо")

        # Создаём работодателя
        self.employer = User.objects.create_user(
            username="employer",
            email="employer@example.com",
            password="TestPassword123!",
            role=User.Role.EMPLOYER
        )

        self.employer_profile = self.employer.employer_profile
        self.employer_profile.company_name = "Test Company"
        self.employer_profile.save()

        # Создаём соискателя
        self.applicant = User.objects.create_user(
            username="applicant",
            email="applicant@example.com",
            password="TestPassword123!",
            role=User.Role.APPLICANT
        )

        self.applicant_profile = self.applicant.applicant_profile

    def test_login(self):
        response = self.client.post(
            "/api/login/",
            {
                "email": "applicant@example.com",
                "password": "TestPassword123!"
            }
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("access", response.data)

    def test_employer_can_create_vacancy(self):
        self.client.force_authenticate(user=self.employer)

        response = self.client.post(
            "/api/vacancies/",
            {
                "title": "Python Developer",
                "description": "Разработка backend-приложений",
                "city": self.city.id,
                "salary_from": 100000,
                "salary_to": 150000,
                "experience_years": 2,
                "specialization": self.specialization.id,
                "work_format": self.work_format.id,
                "status": "published"
            },
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Vacancy.objects.count(), 1)

    def test_applicant_cannot_create_vacancy(self):
        self.client.force_authenticate(user=self.applicant)

        response = self.client.post(
            "/api/vacancies/",
            {
                "title": "Test Vacancy",
                "description": "Test",
                "city": self.city.id,
                "experience_years": 1,
                "specialization": self.specialization.id,
                "work_format": self.work_format.id
            },
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_public_vacancies_are_available(self):
        Vacancy.objects.create(
            employer=self.employer_profile,
            title="Python Developer",
            description="Test description",
            city=self.city,
            specialization=self.specialization,
            work_format=self.work_format,
            status=Vacancy.Status.PUBLISHED
        )

        response = self.client.get("/api/vacancies/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
