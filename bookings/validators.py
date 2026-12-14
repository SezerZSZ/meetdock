from datetime import date
from django.core.exceptions import ValidationError


def validate_business_date(booking_date):
    if booking_date < date.today():
        raise ValidationError("Reservations cannot be scheduled in the past.")
    if booking_date.weekday() >= 5:
        raise ValidationError("Meeting rooms can only be booked Monday through Friday.")
