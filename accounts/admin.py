from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import AppUser, EmployeeProfile

@admin.register(AppUser)
class AppUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'department', 'is_staff', 'is_active')
    fieldsets = UserAdmin.fieldsets + (
        ('Organization Info', {'fields': ('department',)}),
    )

@admin.register(EmployeeProfile)
class EmployeeProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'job_title', 'phone_number')
    search_fields = ('user__username', 'job_title')

# Register your models here.
