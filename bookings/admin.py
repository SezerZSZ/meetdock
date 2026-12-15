from django.contrib import admin
from .models import Reservation

@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ('title', 'room', 'organizer', 'date', 'start_time', 'end_time', 'status')
    list_filter = ('status', 'date', 'room')
    search_fields = ('title', 'organizer__username', 'room__name')
    filter_horizontal = ('attendees',)


# Register your models here.
