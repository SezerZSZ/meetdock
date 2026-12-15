from django.contrib import admin
from .models import MaintenanceTicket

@admin.register(MaintenanceTicket)
class MaintenanceTicketAdmin(admin.ModelAdmin):
    list_display = ('subject', 'room', 'priority', 'is_resolved', 'reported_by', 'reported_at')
    list_filter = ('priority', 'is_resolved')
    search_fields = ('subject', 'room__name')

# Register your models here.
