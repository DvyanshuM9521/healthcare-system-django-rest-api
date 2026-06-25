from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from rest_framework_simplejwt.tokens import RefreshToken

from .models import Patient


def get_tokens_for_user(user):
    refresh = RefreshToken.for_user(user)
    return str(refresh.access_token)


class PatientTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="pat@example.com", email="pat@example.com", password="testpass123"
        )
        self.other_user = User.objects.create_user(
            username="other@example.com", email="other@example.com", password="testpass123"
        )
        self.token = get_tokens_for_user(self.user)
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {self.token}")
        self.list_url = reverse("patient-list-create")
        self.patient_data = {
            "name": "Jane Smith",
            "age": 30,
            "gender": "Female",
            "contact": "9876543210",
        }

    def test_create_patient(self):
        response = self.client.post(self.list_url, self.patient_data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["name"], "Jane Smith")

    def test_list_patients_only_own(self):
        Patient.objects.create(created_by=self.user, name="P1", age=20, gender="M")
        Patient.objects.create(created_by=self.other_user, name="P2", age=25, gender="F")
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]["name"], "P1")

    def test_get_patient_detail(self):
        patient = Patient.objects.create(created_by=self.user, name="P1", age=20, gender="M")
        url = reverse("patient-detail", args=[patient.pk])
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_update_patient(self):
        patient = Patient.objects.create(created_by=self.user, name="Old", age=20, gender="M")
        url = reverse("patient-detail", args=[patient.pk])
        response = self.client.put(url, {"name": "New", "age": 21, "gender": "M"}, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["name"], "New")

    def test_delete_patient(self):
        patient = Patient.objects.create(created_by=self.user, name="ToDelete", age=20, gender="M")
        url = reverse("patient-detail", args=[patient.pk])
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

    def test_cannot_access_other_users_patient(self):
        patient = Patient.objects.create(created_by=self.other_user, name="Other", age=20, gender="M")
        url = reverse("patient-detail", args=[patient.pk])
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_unauthenticated_access_denied(self):
        self.client.credentials()
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
