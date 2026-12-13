
from django.test import TestCase
from django.contrib.auth import get_user_model
from django.urls import reverse

from .models import Artist


class ArtistPermissionsTests(TestCase):

    @classmethod
    def setUpTestData(cls):
        User = get_user_model()

        cls.user = User.objects.create_user(
            username="test_permissions",
            password="TestPassword2026!"
        )

        cls.artist = Artist.objects.create(
            firstname="Artiste",
            lastname="Test"
        )

    def setUp(self):
        self.client.force_login(self.user)

    def test_create_without_permission(self):
        response = self.client.get(
            reverse("artist_create")
        )
        self.assertEqual(response.status_code, 403)

    def test_update_without_permission(self):
        response = self.client.get(
            reverse("artist_update", args=[self.artist.id])
        )
        self.assertEqual(response.status_code, 403)

    def test_delete_without_permission(self):
        response = self.client.get(
            reverse("artist_delete", args=[self.artist.id])
        )
        self.assertEqual(response.status_code, 403)
