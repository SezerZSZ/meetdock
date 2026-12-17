from django.test import TestCase
from datetime import date, timedelta
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from accounts.models import AppUser
from spaces.models import OfficeHub, MeetingRoom

class ApiTests(APITestCase):
    def setUp(self):
        self.user = AppUser.objects.create_user(username='apiuser', email='api@meethub.bg', password='StrongPass123!')
        self.hub = OfficeHub.objects.create(name='Varna Tech', city='Varna', address='Sea Garden 5', floor_count=3)
        self.room = MeetingRoom.objects.create(
            hub=self.hub, created_by=self.user, name='Black Sea Room', floor=1, capacity=8, hourly_rate=18.00
        )

    def test_api_room_list_public_access(self):
        response = self.client.get(reverse('api-room-list'))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_api_room_detail_returns_correct_room(self):
        response = self.client.get(reverse('api-room-detail', args=[self.room.pk]))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name'], 'Black Sea Room')

    def test_api_reservations_unauthenticated_denied(self):
        response = self.client.get(reverse('api-reservation-list'))
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_api_reservations_authenticated_list(self):
        self.client.force_authenticate(user=self.user)
        response = self.client.get(reverse('api-reservation-list'))
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_api_create_reservation_authenticated(self):
        self.client.force_authenticate(user=self.user)
        d = date.today() + timedelta(days=1)
        while d.weekday() >= 5:
            d += timedelta(days=1)
        response = self.client.post(reverse('api-reservation-list'), {
            'room': self.room.pk,
            'title': 'API Sprint Demo',
            'date': d.isoformat(),
            'start_time': '11:00:00',
            'end_time': '12:00:00',
        })
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

