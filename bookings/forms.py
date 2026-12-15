from django import forms
from django.core.exceptions import ValidationError
from .models import Reservation

class ReservationCreateForm(forms.ModelForm):
    class Meta:
        model = Reservation
        exclude = ['organizer', 'status', 'created_at']
        widgets = {
            'room': forms.Select(attrs={'class': 'form-select'}),
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Sprint Planning'}),
            'date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'start_time': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
            'end_time': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
            'attendees': forms.SelectMultiple(attrs={'class': 'form-select'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 2, 'placeholder': 'Agenda or catering notes'}),
        }

    def clean(self):
        cleaned_data = super().clean()
        room = cleaned_data.get('room')
        booking_date = cleaned_data.get('date')
        start_time = cleaned_data.get('start_time')
        end_time = cleaned_data.get('end_time')

        if room and not room.is_active:
            raise ValidationError("This meeting room is currently inactive for maintenance.")

        if room and booking_date and start_time and end_time:
            overlapping = Reservation.objects.filter(
                room=room,
                date=booking_date,
                status='CONFIRMED',
                start_time__lt=end_time,
                end_time__gt=start_time,
            )
            if self.instance.pk:
                overlapping = overlapping.exclude(pk=self.instance.pk)
            if overlapping.exists():
                raise ValidationError("This room is already booked during the selected time window.")

        return cleaned_data

class ReservationEditForm(ReservationCreateForm):
    class Meta(ReservationCreateForm.Meta):
        exclude = ['organizer', 'created_at']
        widgets = {
            **ReservationCreateForm.Meta.widgets,
            'status': forms.Select(attrs={'class': 'form-select'}),
        }
