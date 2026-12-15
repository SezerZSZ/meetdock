from django.contrib import admin
from .models import OfficeHub, Amenity, MeetingRoom

@admin.register(OfficeHub)
class OfficeHubAdmin(admin.ModelAdmin):
    list_display = ('name', 'city', 'address', 'floor_count')
    search_fields = ('name', 'city')

@admin.register(Amenity)
class AmenityAdmin(admin.ModelAdmin):
    list_display = ('name', 'icon_class')

@admin.register(MeetingRoom)
class MeetingRoomAdmin(admin.ModelAdmin):
    list_display = ('name', 'hub', 'floor', 'capacity', 'hourly_rate', 'is_active')
    list_filter = ('hub', 'is_active')
    search_fields = ('name', 'hub__name')
    filter_horizontal = ('amenities',)

# Register your models here.
