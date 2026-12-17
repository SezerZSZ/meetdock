from django.db import IntegrityError
from django.test import TestCase
from django.urls import reverse
from accounts.models import AppUser
from .models import OfficeHub, MeetingRoom

class SpacesTests(TestCase):
    def setUp(self):
        self.owner = AppUser.objects.create_user(username='owner', email='owner@meethub.bg', password='StrongPass123!')
        self.other = AppUser.objects.create_user(username='other', email='other@meethub.bg', password='StrongPass123!')
        self.hub = OfficeHub.objects.create(name='Sofia Central', city='Sofia', address='Vitosha Blvd 1', floor_count=4)
        self.room = MeetingRoom.objects.create(
            hub=self.hub, created_by=self.owner, name='Vitosha Room', floor=2, capacity=12, hourly_rate=25.00
        )

    def test_unique_room_name_per_hub_constraint(self):
        with self.assertRaises(IntegrityError):
            MeetingRoom.objects.create(
                hub=self.hub, created_by=self.owner, name='Vitosha Room', floor=3, capacity=8, hourly_rate=15.00
            )

    def test_home_page_renders_publicly(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)

    def test_room_list_filter_by_capacity(self):
        response = self.client.get(reverse('room-list'), {'capacity': '20'})
        self.assertNotContains(response, 'Vitosha Room')

    def test_room_detail_page_renders(self):
        response = self.client.get(reverse('room-detail', args=[self.room.pk]))
        self.assertEqual(response.status_code, 200)

    def test_room_edit_forbidden_for_non_owner(self):
        self.client.force_login(self.other)
        response = self.client.get(reverse('room-edit', args=[self.room.pk]))
        self.assertEqual(response.status_code, 403)

    def test_room_edit_allowed_for_owner(self):
        self.client.force_login(self.owner)
        response = self.client.get(reverse('room-edit', args=[self.room.pk]))
        self.assertEqual(response.status_code, 200)
