from django.test import TestCase
from datetime import date, time, timedelta
from django.core import mail
from django.core.exceptions import ValidationError
from django.test import TestCase
from django.urls import reverse
from accounts.models import AppUser
from spaces.models import OfficeHub, MeetingRoom
from .forms import ReservationCreateForm
from .models import Reservation

def next_weekday():
    d = date.today() + timedelta(days=1)
    while d.weekday() >= 5:
        d += timedelta(days=1)
    return d

class BookingsTests(TestCase):
    def setUp(self):
        self.user = AppUser.objects.create_user(username='nikolay', email='nik@meethub.bg', password='StrongPass123!')
        self.hub = OfficeHub.objects.create(name='Plovdiv Hub', city='Plovdiv', address='Main St 10', floor_count=2)
        self.room = MeetingRoom.objects.create(
            hub=self.hub, created_by=self.user, name='Maritsa Hall', floor=1, capacity=10, hourly_rate=20.00
        )
        self.booking_day = next_weekday()

    def test_duration_hours_property(self):
        res = Reservation.objects.create(
            room=self.room, organizer=self.user, title='Sync',
            date=self.booking_day, start_time=time(10, 0), end_time=time(11, 30)
        )
        self.assertEqual(res.duration_hours, 1.5)

    def test_end_time_before_start_time_raises_validation_error(self):
        res = Reservation(
            room=self.room, organizer=self.user, title='Invalid',
            date=self.booking_day, start_time=time(14, 0), end_time=time(13, 0)
        )
        with self.assertRaises(ValidationError):
            res.full_clean()

    def test_past_date_validator_rejects_yesterday(self):
        res = Reservation(
            room=self.room, organizer=self.user, title='Past',
            date=date.today() - timedelta(days=1), start_time=time(10, 0), end_time=time(11, 0)
        )
        with self.assertRaises(ValidationError):
            res.full_clean()

    def test_overlapping_reservation_blocked_by_form(self):
        Reservation.objects.create(
            room=self.room, organizer=self.user, title='First Meeting',
            date=self.booking_day, start_time=time(9, 0), end_time=time(11, 0)
        )
        form = ReservationCreateForm(data={
            'room': self.room.pk,
            'title': 'Conflicting Meeting',
            'date': self.booking_day,
            'start_time': '10:00',
            'end_time': '12:00',
        })
        self.assertFalse(form.is_valid())

    def test_creating_reservation_triggers_async_email(self):
        self.client.force_login(self.user)
        response = self.client.post(reverse('reservation-create'), {
            'room': self.room.pk,
            'title': 'Architecture Review',
            'date': self.booking_day.isoformat(),
            'start_time': '14:00',
            'end_time': '15:00',
            'notes': '',
        })
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Reservation.objects.count(), 1)
        self.assertEqual(len(mail.outbox), 1)
        self.assertIn('Architecture Review', mail.outbox[0].subject)

    def test_reservation_list_requires_authentication(self):
        response = self.client.get(reverse('reservation-list'))
        self.assertEqual(response.status_code, 302)

