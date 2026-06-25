from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from rest_framework_simplejwt.tokens import RefreshToken

from patients.models import Patient
from doctors.models import Doctor
from .models import PatientDoctorMapping


def get_tokens_for_user(user):
    return str(RefreshToken.for_user(user).access_token)


class MappingTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="map@example.com", email="map@example.com", password="testpass123"
        )
        self.token = get_tokens_for_user(self.user)
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {self.token}")
        self.patient = Patient.objects.create(created_by=self.user, name="P", age=30, gender="M")
        self.doctor = Doctor.objects.create(name="D", specialization="S", email="d@h.com")
        self.list_url = reverse("mapping-list-create")

    def test_assign_doctor_to_patient(self):
        response = self.client.post(
            self.list_url, {"patient": self.patient.pk, "doctor": self.doctor.pk}, format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_duplicate_mapping_rejected(self):
        PatientDoctorMapping.objects.create(patient=self.patient, doctor=self.doctor)
        response = self.client.post(
            self.list_url, {"patient": self.patient.pk, "doctor": self.doctor.pk}, format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_list_all_mappings(self):
        PatientDoctorMapping.objects.create(patient=self.patient, doctor=self.doctor)
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_get_doctors_for_patient(self):
        PatientDoctorMapping.objects.create(patient=self.patient, doctor=self.doctor)
        url = reverse("mapping-by-patient", args=[self.patient.pk])
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_delete_mapping(self):
        mapping = PatientDoctorMapping.objects.create(patient=self.patient, doctor=self.doctor)
        url = reverse("mapping-delete", args=[mapping.pk])
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

    def test_unauthenticated_denied(self):
        self.client.credentials()
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
