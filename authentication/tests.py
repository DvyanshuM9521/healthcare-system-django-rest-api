from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase


class AuthTests(APITestCase):
    def setUp(self):
        self.register_url = reverse("auth-register")
        self.login_url = reverse("auth-login")
        self.valid_user = {
            "name": "Test User",
            "email": "test@example.com",
            "password": "strongpass123",
        }

    def test_register_success(self):
        response = self.client.post(self.register_url, self.valid_user, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertIn("email", response.data)

    def test_register_duplicate_email(self):
        self.client.post(self.register_url, self.valid_user, format="json")
        response = self.client.post(self.register_url, self.valid_user, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_register_missing_fields(self):
        response = self.client.post(self.register_url, {"email": "x@x.com"}, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_login_success(self):
        self.client.post(self.register_url, self.valid_user, format="json")
        response = self.client.post(
            self.login_url,
            {"email": self.valid_user["email"], "password": self.valid_user["password"]},
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("access", response.data)
        self.assertIn("refresh", response.data)

    def test_login_wrong_password(self):
        self.client.post(self.register_url, self.valid_user, format="json")
        response = self.client.post(
            self.login_url,
            {"email": self.valid_user["email"], "password": "wrongpass"},
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_login_nonexistent_user(self):
        response = self.client.post(
            self.login_url,
            {"email": "nobody@example.com", "password": "irrelevant"},
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
