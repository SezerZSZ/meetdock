from django.test import TestCase
from django.test import TestCase
from django.urls import reverse
from .models import AppUser, EmployeeProfile

class AccountsTests(TestCase):
    def test_profile_created_automatically_via_signal(self):
        user = AppUser.objects.create_user(username='ivan', email='ivan@meethub.bg', password='StrongPass123!')
        self.assertTrue(EmployeeProfile.objects.filter(user=user).exists())

    def test_register_view_creates_user_and_logs_in(self):
        response = self.client.post(reverse('register'), {
            'username': 'maria',
            'email': 'maria@meethub.bg',
            'first_name': 'Maria',
            'last_name': 'Petrova',
            'department': 'Design',
            'password1': 'ComplexPass123!',
            'password2': 'ComplexPass123!',
        })
        self.assertEqual(response.status_code, 302)
        self.assertTrue(AppUser.objects.filter(username='maria').exists())

    def test_profile_detail_requires_login(self):
        response = self.client.get(reverse('profile-detail'))
        self.assertEqual(response.status_code, 302)

    def test_profile_detail_loads_for_authenticated_user(self):
        user = AppUser.objects.create_user(username='georgi', email='g@meethub.bg', password='StrongPass123!')
        self.client.force_login(user)
        response = self.client.get(reverse('profile-detail'))
        self.assertEqual(response.status_code, 200)

    def test_profile_edit_disabled_email_cannot_be_overwritten(self):
        user = AppUser.objects.create_user(username='elena', email='elena@meethub.bg', password='StrongPass123!')
        self.client.force_login(user)
        self.client.post(reverse('profile-edit'), {
            'account_email': 'hacked@evil.com',
            'job_title': 'QA Engineer',
            'phone_number': '+359888000111',
            'bio': 'Testing MeetHub',
        })
        user.refresh_from_db()
        self.assertEqual(user.email, 'elena@meethub.bg')



