from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from rest_framework_simplejwt.tokens import RefreshToken

from .models import Doctor


def get_tokens_for_user(user):
    return str(RefreshToken.for_user(user).access_token)


class DoctorTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="doc@example.com", email="doc@example.com", password="testpass123"
        )
        self.token = get_tokens_for_user(self.user)
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {self.token}")
        self.list_url = reverse("doctor-list-create")
        self.doctor_data = {
            "name": "Dr. Alan Grant",
            "specialization": "Cardiology",
            "email": "alan@hospital.com",
            "contact": "9000000001",
        }

    def test_create_doctor(self):
        response = self.client.post(self.list_url, self.doctor_data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_list_doctors(self):
        Doctor.objects.create(name="D1", specialization="S1", email="d1@h.com")
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(len(response.data), 1)

    def test_get_doctor_detail(self):
        doctor = Doctor.objects.create(name="D1", specialization="S1", email="d1@h.com")
        url = reverse("doctor-detail", args=[doctor.pk])
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_update_doctor(self):
        doctor = Doctor.objects.create(name="Old", specialization="Old", email="old@h.com")
        url = reverse("doctor-detail", args=[doctor.pk])
        response = self.client.put(url, {"name": "New", "specialization": "New", "email": "new@h.com"}, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_delete_doctor(self):
        doctor = Doctor.objects.create(name="D", specialization="S", email="d@h.com")
        url = reverse("doctor-detail", args=[doctor.pk])
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

    def test_unauthenticated_denied(self):
        self.client.credentials()
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
