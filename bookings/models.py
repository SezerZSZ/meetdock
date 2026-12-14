from datetime import datetime
from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models
from .validators import validate_business_date


class Reservation(models.Model):
    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('CONFIRMED', 'Confirmed'),
        ('CANCELLED', 'Cancelled'),
    ]

    room = models.ForeignKey('spaces.MeetingRoom', on_delete=models.CASCADE, related_name='reservations')
    organizer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='organized_reservations')
    title = models.CharField(max_length=150)
    date = models.DateField(validators=[validate_business_date])
    start_time = models.TimeField()
    end_time = models.TimeField()
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='CONFIRMED')
    attendees = models.ManyToManyField(settings.AUTH_USER_MODEL, blank=True, related_name='invited_reservations')
    notes = models.TextField(max_length=500, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date', 'start_time']

    @property
    def duration_hours(self):
        start_dt = datetime.combine(self.date, self.start_time)
        end_dt = datetime.combine(self.date, self.end_time)
        seconds = (end_dt - start_dt).total_seconds()
        return round(seconds / 3600, 2)

    def clean(self):
        super().clean()
        if self.start_time and self.end_time and self.end_time <= self.start_time:
            raise ValidationError("End time must be after start time.")

    def __str__(self):
        return f"{self.title} ({self.room.name} on {self.date})"
