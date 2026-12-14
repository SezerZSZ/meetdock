from django.conf import settings
from django.db import models


class MaintenanceTicket(models.Model):
    PRIORITY_CHOICES = [
        ('LOW', 'Low'),
        ('MEDIUM', 'Medium'),
        ('HIGH', 'High'),
    ]

    room = models.ForeignKey('spaces.MeetingRoom', on_delete=models.CASCADE, related_name='tickets')
    reported_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='reported_tickets')
    subject = models.CharField(max_length=140)
    description = models.TextField()
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default='MEDIUM')
    is_resolved = models.BooleanField(default=False)
    reported_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['is_resolved', '-reported_at']

    def __str__(self):
        return f"[{self.priority}] {self.subject} - {self.room.name}"
