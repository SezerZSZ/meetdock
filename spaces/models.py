from django.conf import settings
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models


class OfficeHub(models.Model):
    name = models.CharField(max_length=120, unique=True)
    city = models.CharField(max_length=80)
    address = models.CharField(max_length=200)
    floor_count = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.name} ({self.city})"


class Amenity(models.Model):
    name = models.CharField(max_length=60, unique=True)
    icon_class = models.CharField(max_length=50, default='bi-check-circle')

    class Meta:
        verbose_name_plural = 'Amenities'

    def __str__(self):
        return self.name


class MeetingRoom(models.Model):
    hub = models.ForeignKey(OfficeHub, on_delete=models.CASCADE, related_name='rooms')
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='managed_rooms')
    name = models.CharField(max_length=100)
    floor = models.IntegerField(default=1)
    capacity = models.PositiveIntegerField(validators=[MinValueValidator(1), MaxValueValidator(100)])
    hourly_rate = models.DecimalField(max_digits=6, decimal_places=2, default=0.00)
    is_active = models.BooleanField(default=True)
    photo = models.ImageField(upload_to='rooms/', blank=True, null=True)
    amenities = models.ManyToManyField(Amenity, blank=True, related_name='rooms')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['hub', 'name']
        constraints = [
            models.UniqueConstraint(
                fields=['hub', 'name'],
                name='unique_room_name_per_hub'
            )
        ]

    @property
    def open_tickets_count(self):
        return self.tickets.filter(is_resolved=False).count()

    def __str__(self):
        return f"{self.name} - {self.hub.name}"
