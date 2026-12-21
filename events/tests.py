from django.contrib.auth import get_user_model
from django.utils import timezone
from rest_framework import status
from rest_framework.test import APITestCase
from .models import Event

User = get_user_model()


class EventBookingTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="u1", password="p123456")
        self.event = Event.objects.create(
            title="Meetup",
            date=timezone.now(),
            location="Osh",
            max_participants=1,
        )

    def test_empty_payload_rejected(self):
        self.client.force_authenticate(self.user)
        res = self.client.post("/api/events/", {}, format="json")
        self.assertEqual(res.status_code, status.HTTP_400_BAD_REQUEST)

    def test_wrong_types_rejected(self):
        self.client.force_authenticate(self.user)
        res = self.client.post(
            "/api/events/",
            {"title": "X", "date": "bad", "location": "Osh", "max_participants": "nope"},
            format="json",
        )
        self.assertEqual(res.status_code, status.HTTP_400_BAD_REQUEST)

    def test_missing_id_returns_404(self):
        res = self.client.get("/api/events/999999/")
        self.assertEqual(res.status_code, status.HTTP_404_NOT_FOUND)

    def test_duplicate_booking_and_capacity_limit(self):
        self.client.force_authenticate(self.user)
        payload = {"event": self.event.id, "full_name": "Test", "email": "a@example.com"}
        self.assertEqual(self.client.post("/api/bookings/", payload, format="json").status_code, status.HTTP_201_CREATED)
        self.assertEqual(self.client.post("/api/bookings/", payload, format="json").status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            self.client.post("/api/bookings/", {"event": self.event.id, "full_name": "Other", "email": "b@example.com"}, format="json").status_code,
            status.HTTP_400_BAD_REQUEST,
        )

    def test_unauthenticated_booking_blocked(self):
        res = self.client.post("/api/bookings/", {"event": self.event.id, "full_name": "Anon", "email": "x@example.com"}, format="json")
        self.assertIn(res.status_code, (status.HTTP_401_UNAUTHORIZED, status.HTTP_403_FORBIDDEN))

    def test_invalid_http_method(self):
        res = self.client.delete("/api/events/")
        self.assertEqual(res.status_code, status.HTTP_405_METHOD_NOT_ALLOWED)